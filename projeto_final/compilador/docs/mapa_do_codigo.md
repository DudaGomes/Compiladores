# Mapa do código: onde cada coisa é feita

O compilador segue as fases do livro *Compiladores: princípios, técnicas e ferramentas* (Aho, Lam,
Sethi e Ullman, 2ª ed., cap. 1), cada uma num arquivo:

```
fonte (.qpo, pela entrada padrão)
  │  quipo.py: ler_fonte()
  ▼
fase1_lexica.py ........ tokens            regras em gramatica/QuipoLexer.g4
  ▼
fase2_sintatica.py ..... árvore sintática  regras em gramatica/QuipoParser.g4
  ▼
fase3_semantica.py ..... árvore anotada    regras S1–S27 (docs/regras.md)
  │                      usa tabela_simbolos.py e tipos.py
  ▼
fase4_gerador_llvm.py .. LLVM IR           tradução (docs/traducao.md)
  │                      usa ambiente_execucao.py
  ▼
clang .................. executável        quipo.py: gerar_executavel()
```

A função que liga tudo é `compilar()` em `quipo.py`: uma chamada por fase, quatro no total (léxica →
sintática → semântica → geração de LLVM IR); o `if erros: raise` só interrompe quando a fase 3 acha
erro. O clang é chamado depois, em `gerar_executavel()`.

Como achar as coisas no código:
- cada regra semântica aparece como `Sxx` na docstring do método que a verifica (`Regra Sxx` ou
  `Regras Sxx e Syy`) ou num comentário `# Sxx` na linha exata; procure com
  `grep -nw S12 fase3_semantica.py` (troque S12 pela regra);
- na fase 3 cada sentença é verificada por `s_<Regra>` e cada nível de expressão por `x_<Regra>`;
  na fase 4, os métodos de mesmo nome geram o código. Ex.: a regra `durante` da gramática é
  verificada por `AnalisadorSemantico.s_Durante` e traduzida por `GeradorLLVM.s_Durante`;
- as seções dos arquivos têm o item da especificação (`ITEM I: tipos`, `ITEM II: expressões`...).

---

## 1. Construções da linguagem

| Construção | Token(s) (`QuipoLexer.g4`) | Regra (`QuipoParser.g4`) | Verificação (`fase3_semantica.py`) | Tradução (`fase4_gerador_llvm.py`) |
|---|---|---|---|---|
| `x é T` / `x é T vale e` | `EH`, `VALE` | `declaracao` | `declaracao` (S1–S4, S6), `armazenar` (S11, S12) | `s_Declaracao`, `alocar`, `inicializar` |
| `x é T fixo em 10` | `FIXO`, `EM` | `declaracao`, `literal` | `declaracao` (S5), na 1ª passada se global | nenhuma: o valor é usado direto (`carregar_simbolo`) |
| tipos básicos | `T_INTEIRO` `T_REAL` `T_TEXTO` `T_LOGICO` | `tipoBasico` | `tipo_basico` | `ty()` (`i32`, `double`, `ptr`, `i1`) |
| `fileira 1 até 10 de T` | `FILEIRA`, `ATE`, `DE` | `tipo`, `limite`, `tipoElem` | `tipo_fileira`, `limite_de_fileira` (S7; no máximo 100.000.000 posições, `MAIOR_FILEIRA`) | `ty()` → `[N x T]` |
| `ficha Nome << ... >>` | `FICHA`, `ABRE`, `FECHA` | `declFicha`, `campo` | `decl_ficha` (S8) | `gerar` → `%ficha.Nome.k = type {...}` |
| `tipo Nota é real de 0 até 10` | `TIPO` | `declTipo`, `limiteNum` | `decl_tipo`, `limite_de_tipo` (S9) | `verificar_faixa` → `@__qp_faixa_i32/f64` |
| `alvo recebe e` | `RECEBE` | `atribuicao`, `alvo` | `s_Atribuicao` (S11) | `s_Atribuicao` |
| `v@i` | `ARROBA` | `seletor`, `indice` | `seletores`, `indice` (S13, S14) | `endereco` → `@__qp_indice` + `getelementptr` |
| `p:campo` | `DOISP` | `seletor` | `seletores` (S14) | `endereco` → `getelementptr` |
| `quando ... contrario ...` | `QUANDO`, `CONTRARIO` | `condicional` | `s_Condicional`, `condicao` (S19) | `s_Condicional`, `_condicional` |
| `durante C << >>` | `DURANTE` | `durante` | `s_Durante` (S19) | `s_Durante` |
| `conte i em A até B pulando P` | `CONTE`, `PULANDO` | `conte` | `s_Conte` (S20) | `s_Conte` |
| `basta` | `BASTA` | `interrupcao` | `s_Interrupcao` (S21) | `s_Interrupcao` |
| `receita f usa p é T dá T exige C` | `RECEITA`, `USA`, `DA`, `EXIGE` | `declReceita`, `param`, `tipoRetorno` | `assinatura` (1ª passada, S22), `corpo_receita` (S23, S24) | `receita` |
| `devolva e` | `DEVOLVA` | `retorno` | `s_Retorno` (S24) | `s_Retorno` |
| `f[a, b]` | `ACOL`, `FCOL`, `VIRG` | `chamada`, `argumento` | `chamada`, `argumentos_receita` (S25, S26) | `chamada` |
| `mostre[x com 2 casas]` | `COM`, `CASAS` | `argumento` | `nativa` (S27) | `nativa` → `@__qp_escreve_*` |
| `# comentário` | `COMENTARIO` (descartado) | nenhuma | nenhuma | nenhuma |

## 2. Expressões (item II), da precedência mais fraca para a mais forte

| Operadores | Token(s) | Regra | Verificação | Tradução |
|---|---|---|---|---|
| `.ou.` | `OU_LOG` | `ou` | `x_Ou` → `_logica` (S17) | `x_Ou` → `_logica` (curto-circuito) |
| `.e.` | `E_LOG` | `e` | `x_E` → `_logica` (S17) | `x_E` → `_logica` |
| `.nao.` | `NAO` | `nao` | `x_Nao` (S17) | `x_Nao` → `xor i1` |
| `=` `~=` | `IGUAL`, `DIF` | `igualdade` | `x_Igualdade` (S16) | `_comparar` → `icmp`/`fcmp`/`strcmp` |
| `<` `<=` `>` `>=` | `MENOR` ... `MAIORIG` | `relacional` | `x_Relacional` (S16) | `_comparar` |
| `+` `-` | `MAIS`, `MENOS` | `aditiva` | `_aritmetica` (S15) | `_aritmetica` |
| `*` `/` `quociente` `resto` | `VEZES` `BARRA` `QUOCIENTE` `RESTO` | `mult` | `_aritmetica` (S15, S18) | `_aritmetica` (+ `@__qp_divisor_*`; `_divisao_inteira` para `quociente`/`resto`) |
| `-x` | `MENOS` | `unaria` | `x_Unaria` (S15) | `x_Unaria` |
| `^` | `POT` | `potencia` | `x_Potencia` (S15, S18) | `x_Potencia` → `@__qp_pot_i32` ou `@llvm.pow.f64` |
| literais, nome, `(e)` | `INT_LIT` `REAL_LIT` `TEXTO_LIT` `ID` | `primaria` | `x_Primaria`, `usar_nome` | `x_Primaria`, `literal` |

Expressões constantes (ex.: `2 * 3 + 1`) são calculadas na fase 3 (`_calcula`, anotação `.const`) e a
fase 4 escreve só o resultado (`GeradorLLVM.valor`).

## 3. Funções nativas (item III)

Verificadas em `AnalisadorSemantico.nativa` (S27) e traduzidas em `GeradorLLVM.nativa`.

| Nativa | Rotina gerada (`ambiente_execucao.py`) |
|---|---|
| `mostre`, `exiba` | `@__qp_escreve_i32/f64/txt/log`, `@__qp_nova_linha` (só `mostre`) |
| `pegue_inteiro`, `pegue_real`, `pegue_texto` | `@__qp_pegue_i32/f64/txt` |
| `acabou` | `@__qp_acabou` |
| `soma_de`, `produto_de`, `maior_de`, `menor_de`, `media_de` | `@__qp_<nome>_i32` ou `_double` (função `reducao`) |
| `tamanho`, `primeiro_indice`, `ultimo_indice` | nenhuma: valor conhecido na compilação |
| `comprimento` | `@strlen` da biblioteca C |
| `raiz` | `@__qp_raiz` (erro se negativo) |
| `absoluto` | `@llvm.abs.i32` / `@llvm.fabs.f64` |
| `inteiro_de` | `fptosi` |

## 4. Erros: onde cada mensagem nasce

| Mensagem | Onde |
|---|---|
| `Erro léxico na linha N: ...` | `fase1_lexica.analisar` (tokens `ERRO`, `HABITO`, `TEXTO_ABERTO`; inteiro ou real grande demais); arquivo que não está em UTF-8: `quipo.ler_fonte` |
| `Erro sintático na linha N: ...` | `fase2_sintatica._Ouvinte` → `_explicar` (dicas; as de declaração em `_dica_de_tipo` e as de escrita de números e índices em `_dica_de_escrita`) ou `_fim_inesperado`; aninhamento profundo demais: `quipo.main` (`RecursionError`) |
| `Erro semântico na linha N: ...` | `AnalisadorSemantico.erro`, chamado pelas regras S1–S27; o prefixo é posto em `quipo.compilar` |
| `Erro de execução na linha N: ...` | rotinas de `ambiente_execucao.py` (função interna `falha`) |

Os erros léxicos e semânticos são informados todos de uma vez; o sintático para no primeiro.

## 5. Estruturas de dados

| O quê | Onde |
|---|---|
| tabela de símbolos encadeada (livro, seção 2.7) | `tabela_simbolos.py`: `Simbolo`, `Escopo`; busca em `AnalisadorSemantico.buscar`; inserção em `declarar` |
| expressões de tipo (livro, seção 6.3) | `tipos.py`: `Basico`, `Faixa`, `Fileira`, `Ficha`, `Receita`, `ERRO`, `VAZIO` |
| compatibilidade de tipos e conversão inteiro→real (S10) | `tipos.atribuivel`, `tipos.mesmo_tipo`; conversão em `GeradorLLVM.converter` |
| nomes únicos no IR (`%t5`, `@g.x.3`, `durante.cond.7`) | `GeradorLLVM.numero`, `novo`, `temp` |
