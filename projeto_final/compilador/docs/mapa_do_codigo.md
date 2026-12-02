# Mapa do código: onde cada coisa é feita

Para responder rápido a "onde isso é feito?". No editor, `Cmd+P` (ou `Ctrl+P`) abre o arquivo e `Cmd+Shift+O` leva à função. No terminal, `grep -n "def conforme" *.py` mostra o arquivo e a linha; `grep -nw S12 fase3_semantica.py` acha uma regra semântica.

O compilador segue as fases do livro (Aho, Lam, Sethi e Ullman, *Compiladores: princípios, técnicas e ferramentas*, 2ª ed., seção 1.2), uma por arquivo:

```
fonte (.qpo, pela entrada padrão)
  │  quipo.py: ler_fonte (UTF-8, BOM, UTF-16, Latin-1, fins de linha)
  ▼
fase1_lexica.py ........ tokens            regras em gramatica/QuipoLexer.g4
  ▼
fase2_sintatica.py ..... árvore sintática  regras em gramatica/QuipoParser.g4
  ▼
fase3_semantica.py ..... árvore anotada    regras S1 a S31 (docs/regras.md); usa tipos.py
  ▼
fase4_gerador_llvm.py .. LLVM IR           tradução (docs/traducao.md); usa vendor/llvmlite (ir)
  ▼
clang .................. executável        quipo.py: gera_executavel, ligando ambiente_execucao.c
```

A função que liga as fases 1 a 3 é `compila_fonte` em `quipo.py` (uma chamada por fase; para na primeira que tiver erro). `compila_com_pilha_grande` roda `compila_fonte` e a fase 4 (`Gerador().programa`) numa thread com 512 MB de pilha. `main` lê a entrada, imprime os erros ou a IR, grava o `.ll` e chama `gera_executavel`.

| Arquivo | O que tem |
|---|---|
| `quipo.py` | `main`, `ler_fonte`, `compila_fonte`, `compila_com_pilha_grande`, `escolhe_backend`, `gera_executavel`, `apagar_saidas_antigas` |
| `fase1_lexica.py` | `tokens` (normaliza NFC e lê os tokens), `erros_lexicos` (mensagens com sugestão) |
| `fase2_sintatica.py` | `analisa` (monta a árvore; troca o ouvinte de erros do ANTLR pelo `Coletor`), `explica` (escolhe a mensagem do erro sintático), `fim_do_programa` (bloco sem `>>`) |
| `fase3_semantica.py` | classe `Analisador`: escopo, tipos, expressões estáticas e regras do Ada |
| `fase4_gerador_llvm.py` | classe `Gerador`: tradução para LLVM IR |
| `tipos.py` | tipos (`Basico`, `Faixa`, `Fileira`, `Ficha`, `ERRO`), `Simbolo`, `Receita`, `normaliza`, `mesmo_tipo` |
| `ambiente_execucao.c` | biblioteca de execução ligada a todo programa: entrada, saída, verificações, reduções, mensagens de erro de execução, pilha esgotada |
| `gramatica/*.g4` | regras léxicas e sintáticas (ANTLR) |
| `gerado/` | analisadores gerados pelo ANTLR (não editar; `./gerar_parser.sh` gera de novo) |
| `antlr4/`, `vendor/llvmlite/` | bibliotecas embutidas: runtime Python do ANTLR 4.13.2 e a parte `ir` do llvmlite 0.50 (Python puro, licença BSD em `vendor/llvmlite/LICENSE`) |

Na fase 3 e na fase 4, os métodos têm o nome da regra da gramática: a regra `conte` é verificada por `Analisador.conte` e traduzida por `Gerador.conte`. Os despachos estão em `Analisador.sentenca`/`Analisador.expr` e `Gerador.sentenca`/`Gerador.val` (um dicionário do tipo do nó para o método).

---

## 1. Construções da linguagem

| Construção | Token(s) (`QuipoLexer.g4`) | Regra (`QuipoParser.g4`) | Verificação (`fase3_semantica.py`) | Tradução (`fase4_gerador_llvm.py`) | `ambiente_execucao.c` |
|---|---|---|---|---|---|
| `x é T` / `x é T vale e` | `ID`, `EH`, `VALE` | `declaracao` | `declaracao`, `declara`, `compativel` (S1–S4, S6, S18) | `declaracao`, `local`, `guarda`, `inicializa` | `qp_aloca` (local grande) |
| `X é T fixo em e` | `FIXO`, `EM` | `declaracao` | `declaracao`, `estatico` (S15, S18) | nenhuma: o valor estático é usado direto (`val`, `const`) | — |
| tipos básicos | `INTEIRO`, `REAL`, `TEXTO_KW`, `LOGICO` | `tipoBase` | `tipo_base` | `lt` (`i32`, `double`, `i8*`, `i1`) | — |
| `fileira A até B de T` | `FILEIRA`, `ATE`, `DE` | `tipo` (`tipoFileira`) | `tipo` (S15, S20) | `lt` → `[N x T]`, `inicializa` | — |
| `ficha Nome << ... >>` | `FICHA`, `ABRE`, `FECHA` | `declFicha`, `campo` | `decl_ficha`, `contem_a_si_mesma` (S2, S13) | `lt` → `%"ficha.nome"` | — |
| `tipo Nota é real 0.0 até 10.0` | `TIPO` | `declTipo` | `decl_tipo`, `registra_tipo` (S15) | `converte` → conferência | `qp_confere_inteiro`, `qp_confere_real` |
| `alvo recebe e` | `RECEBE` | `atribuicao`, `alvo` | `atribuicao`, `alvo`, `pode_alterar` (S21) | `atribuicao`, `lugar`, `guarda` | — |
| `v@i`, `v@(a até b)` | `ARROBA`, `APAR`, `FPAR` | `seletor` (`indiceInteiro` ... `fatia`) | `seletores`, `indice` (S17, S28) | `lugar`, `aplica`, `indice` | `qp_indice`, `qp_confere_fatia` |
| `p:campo` | `DOIS_PONTOS` | `seletor` (`campoFicha`) | `seletores` | `aplica` → `getelementptr` | — |
| `quando ... contrario ...` | `QUANDO`, `CONTRARIO` | `condicional` | `condicional`, `condicao` (S10) | `condicional` | — |
| `conforme ... sendo ...` | `CONFORME`, `SENDO` | `conforme`, `ramo`, `opcao` | `conforme` (S23: sobreposição e cobertura) | `conforme` | — |
| `durante c << >>` | `DURANTE` | `durante` | `durante` (S10) | `durante` | — |
| `conte i em a até b pulando p` | `CONTE`, `EM`, `PULANDO` | `conte` | `conte` (S22) | `conte` | — |
| `basta` / `basta quando c` | `BASTA` | `interrupcao` | `interrupcao` (S24) | `interrupcao` (pilha `saidas`) | — |
| `receita ... usa ... dá ... exige ... garante` | `RECEITA`, `USA`, `MUDA`, `DA`, `EXIGE`, `GARANTE` | `declReceita`, `param` | `decl_receita` (S29, S30) | `receita`, `tipo_param` | `qp_confere_pilha`, `qp_erro_exige`, `qp_erro_sem_devolva` |
| `devolva e` | `DEVOLVA`, `DEVOLVIDO` | `retorno` | `retorno` (S29) | `retorno`, `devolve` (garante, `free`, `ret`) | `qp_erro_garante` |
| `f[args]` | `ACOL`, `FCOL`, `VIRGULA` | `chamada`, `argumento` | `chamada`, `argumento_receita` (S25–S27) | `chamada` (descritor de fileira, ponteiros de `muda`) | — |
| nativas (`mostre`, `soma_de`...) | `ID` (nomes pré-declarados), `COM`, `CASAS` | `chamada`, `argumento` | `nativa`, `argumento_solto` (S31) | `nativa` | `qp_mostra_*`, `qp_pegue_*`, `qp_soma_*`... (seção 3) |
| `# comentário` | `COMENTARIO` (`-> skip`) | nenhuma | nenhuma | nenhuma | — |

## 2. Expressões (Item II), da precedência mais fraca para a mais forte

| Operadores | Token(s) | Regra da gramática | Verificação | Tradução | `ambiente_execucao.c` |
|---|---|---|---|---|---|
| `.ou.`, `.e.` | `OP_OU`, `OP_E` | `ou`, `e` | `e_logica` (S10) | `v_logica` (curto-circuito com `phi`) | — |
| `.não.` | `OP_NAO` | `nao` | `e_nao` (S10) | `v_nao` (`xor`) | — |
| `=` `~=` | `IGUAL`, `DIFERENTE` | `igualdade` | `e_igualdade` (S9, S12) | `v_comparacao` | `qp_compara_texto` (textos) |
| `<` `<=` `>` `>=` | `MENOR` ... `MAIOR_IG` | `relacional` | `e_relacional` (S9) | `v_comparacao` | `qp_compara_texto` (textos) |
| `+` `-` `*` `/` `quociente` `resto` | `MAIS` `MENOS` `VEZES` `BARRA` `QUOCIENTE` `RESTO` | `aditiva`, `mult` | `e_aritmetica`, `calcula` (S7, S8, S14, S16) | `v_aritmetica`, `binaria` | `qp_quociente`, `qp_resto`, `qp_erro_estouro`, `qp_erro_divisao` |
| `-x` | `MENOS` | `unaria` | `e_unaria` | `v_unaria`, `negativo_inteiro` | `qp_erro_estouro` |
| `^` | `POTENCIA` | `potencia` | `e_potencia`, `potencia` | `v_potencia` | `qp_potencia_inteiro`, `qp_potencia_real` |
| `v@i`, `p:c`, `f[...]` | `ARROBA`, `DOIS_PONTOS`, `ACOL` | `posfixa` | `e_posfixa`, `seletores` | `v_posfixa`, `lugar_expr` | `qp_indice` |
| literais, nome, `(e)` | `INT_LIT` `REAL_LIT` `TEXTO_LIT` `VERDADE` `MENTIRA` `ID` | `primaria` | `e_primaria` (S1, S19) | `v_primaria`, `const`, `texto` | — |

Uma expressão estática (S14) é calculada na fase 3 (`ctx.est`) e a fase 4 escreve só o resultado (`val` devolve `const`).

## 3. Funções nativas (Item III)

| Nativa | Semântica | Tradução | `ambiente_execucao.c` |
|---|---|---|---|
| `mostre`, `exiba`, `com N casas` | `nativa` | `nativa` | `qp_mostra_inteiro`, `qp_mostra_real`, `qp_mostra_texto`, `qp_mostra_logico`, `qp_nova_linha` |
| `pegue_inteiro`, `pegue_real`, `pegue_texto`, `acabou` | `nativa` | `nativa` | `qp_pegue_inteiro`, `qp_pegue_real`, `qp_pegue_texto`, `qp_acabou` |
| `soma_de`, `produto_de`, `maior_de`, `menor_de`, `media_de` | `nativa` (`REDUCOES`) | `nativa` | `qp_soma_inteiro`, `qp_media_real`... |
| `tamanho`, `primeiro_indice`, `ultimo_indice` | `nativa` | `nativa`, `tamanho_vista` (fileira: lido do descritor) | `qp_tamanho_texto` (texto) |
| `raiz`, `absoluto`, `inteiro_de`, `arredonde` | `nativa` | `nativa` | `qp_raiz`, `qp_absoluto` (real: `fabs` da biblioteca C), `qp_inteiro_de`, `qp_arredonde` |

## 4. Erros: onde cada mensagem nasce

| Mensagem | Onde nasce |
|---|---|
| `Erro léxico na linha N: ...` | `fase1_lexica.py`, `erros_lexicos` (tokens `ERRO_*` da gramática; tabelas `SUGESTAO_SIMBOLO` e `SUGESTAO_CARACTERE`; `erro_de_texto`, `erro_de_caractere`, `dica_do_ponto`). Arquivo que não está em UTF-8: `quipo.py`, `ler_fonte` |
| `Erro sintático na linha N: ...` | `fase2_sintatica.py`: `Coletor.syntaxError` recebe o primeiro erro do ANTLR e chama `explica` (casos em ordem), `dica_de_tipo`, `dica_de_escrita` ou `fim_do_programa`; tabelas `SUGESTAO_PALAVRA`, `PARES`, `CABECALHOS`. Aninhamento profundo demais: `quipo.py`, `compila_com_pilha_grande` (`RecursionError`) |
| `Erro semântico na linha N: ...` | `fase3_semantica.py`, `Analisador.erro`, chamado pelas regras S1 a S31 (`grep -nw S12 fase3_semantica.py`). Nome não visível: `nao_declarado` (tabelas `DICA_VALOR`, `DICA_TIPO`, `DICA_CHAMADA`); tipo errado: `compativel` e `tipo_errado` |
| `Erro de execução na linha N: ...` | a IR decide (`falha_se`, `aplica`, `converte`, `binaria`, `receita`, `retorno` em `fase4_gerador_llvm.py`); a mensagem é escrita por `ambiente_execucao.c` (`qp_para`, chamada pelas `qp_erro_*` e pelas conferências `qp_indice`, `qp_confere_*`...). Tabela completa em `docs/regras.md`, seção 4 |
| `Erro de execução: pilha esgotada (...)` | `ambiente_execucao.c`, `qp_confere_pilha` (chamada no início de cada receita) e, como reserva, `pilha_esgotada` (tratador de sinal) |
| `Erro interno ...` (não deveria acontecer; código 2) | `quipo.py`: falta o clang (`main`), o clang falhou (`gera_executavel`) ou exceção inesperada (rede de segurança no fim do arquivo, sem rastro do Python) |

Os erros léxicos e semânticos são informados todos de uma vez; o sintático para no primeiro. Todos os de compilação saem na **saída padrão** (`print` em `quipo.py`, `main`), com código 1; os de execução saem na **saída de erro**, com código 1.

## 5. Estruturas de dados

| Estrutura | Onde | Para quê |
|---|---|---|
| `Analisador.escopos` | `fase3_semantica.py` | tabela de símbolos: pilha de dicionários, um por escopo; `escopos[0]` é o global (livro, seção 2.7) |
| `Analisador.tipos` | `fase3_semantica.py` | espaço de nomes dos tipos com faixa e fichas |
| `Simbolo`, `Receita` | `tipos.py` | variável, constante, parâmetro, variável de conte; receita (parâmetros, retorno) |
| `Basico`, `Faixa`, `Fileira`, `Ficha`, `ERRO` | `tipos.py` | expressões de tipo (livro, seção 6.3); `ERRO` evita erros em cascata |
| anotações `ctx.t`, `ctx.est`, `ctx.sim`, `ctx.rec` | nós da árvore do ANTLR | passam o resultado da fase 3 para a fase 4 |
| `Ponteiro`, `Vista` | `fase4_gerador_llvm.py` | lugar de um valor; lugar de uma fileira (ponteiro, primeiro, último) |
| `Gerador.saidas` | `fase4_gerador_llvm.py` | blocos de fim dos laços abertos, para o `basta` |
| `Gerador.na_pilha`, `Gerador.no_heap` | `fase4_gerador_llvm.py` | quanto de locais a função já pôs na pilha; locais postas no heap, liberadas em cada `ret` |
