# Cola da apresentação: compilador Quipo (Etapa 2)

**Antes de entrar:** copiar `compilador` para `~/Desktop/compilador_quipo` e apresentar de lá (o HD externo é lento e já desmontou); `cd ~/Desktop/compilador_quipo`, depois `./demo.sh 0` e `python3 testar.py` → `Total: 89 exemplos, 0 falha(s).` **Durante:** `./demo.sh N` roda o passo N e volta ao prompt.

## Ordem e quem fala (cerca de 15 min)

| Tempo | Quem | Item | Terminal | Abrir no editor |
|---|---|---|---|---|
| 0:00 | Maria Eduarda | abertura | — | `README.md` (diagrama) · `quipo.py` `compilar` 40 |
| 1:00 | Maria Eduarda | **a** regras | — | `QuipoLexer.g4` 6–36, 39, 66–76 · `QuipoParser.g4` 5, 22–40, 43–54 · `docs/regras.md` §3 · `fase3_semantica.py` `s_Conte` 523 |
| 4:00 | Pedro | **b** tradução | `./demo.sh 4` (5) | `docs/traducao.md` §1–2 · `fase4_gerador_llvm.py` `s_Conte` 339 |
| 6:30 | Pedro | **c** linha de comando | `./demo.sh 6` | `quipo.py` `ler_fonte` 50, `main` 113 (`print(m)` 125), `gerar_executavel` 89, IR 143 · `README.md` §1–3 |
| 8:30 | Maria Eduarda | **d** iniciante | `./demo.sh 1`, `7` | `exemplos/iniciante` |
| 10:30 | Pedro | **e** intermediário | `./demo.sh 2`, `8` | `exemplos/intermediario` |
| 12:00 | Maria Eduarda | **f** avançado | `./demo.sh 3`, `9`, `10`, `11` | `exemplos/avancado` |
| 14:00 | Pedro | fechamento + ponto extra | `./demo.sh 12` | tabela abaixo · `docs/mapa_do_codigo.md` |

Passos: 1 iniciante ok · 2 intermediário ok · 3 avançado ok · 4 IR · 5 curto-circuito · 6 erro na saída padrão · 7 léxico · 8 sintático · 9 semântico · 10 vários erros sem cascata · 11 erros de execução · 12 `testar.py` · 13 programa na hora. Cortar primeiro o 5 e o 10.

## Comandos essenciais

```
./quipo -o /tmp/prog < exemplos/iniciante/ok/06_entrada_e_utilidades.qpo
/tmp/prog < exemplos/iniciante/ok/06_entrada_e_utilidades.in
./quipo < exemplos/iniciante/erro/04_lexico_igual_duplo.qpo
python3 testar.py avancado
grep -n "def s_Conte" *.py
grep -nw S12 fase3_semantica.py
```

1ª: compila (código 0 e imprime a IR; 1 = erro de compilação; 2 = erro interno) · 2ª: executa com entrada · 3ª: erro léxico com a linha, na saída padrão · 4ª: testes de um nível · 5ª e 6ª: achar função ou regra.

## Pergunta provável → onde está (arquivo:função linha)

| Pergunta | Onde |
|---|---|
| Onde começa? Onde as fases são chamadas? | `quipo.py`: `main` 113 → `compilar` 40 (léxico, sintático, semântico, LLVM) |
| Onde o token é reconhecido? Palavra reservada? | `QuipoLexer.g4` 6–36 (antes de `ID` 71) · `fase1_lexica.py`: `analisar` 35, `DICAS` 17 |
| Onde a árvore é montada? Erro sintático? | `fase2_sintatica.py`: `analisar` 45, `_Ouvinte.syntaxError` 56, `_explicar` 80, `_fim_inesperado` 64 |
| Precedência e associatividade? | `QuipoParser.g4` 43–54 (escada `ou` → `primaria`; `potencia` 52 à direita) |
| Tabela de símbolos? Escopo? | `tabela_simbolos.py`: `Simbolo` 11, `Escopo` 27 · `fase3_semantica.py`: `buscar` 113, `declarar` 127, `entrar`/`sair` 160/163 |
| Onde os tipos estão declarados? | `tipos.py`: `Basico` 26, `INTEIRO`… 36–39, `ERRO` 51, `Faixa` 54, `Fileira` 65, `Ficha` 86, `atribuivel` 126 · LLVM: `fase4_gerador_llvm.py:ty` 32 |
| Verificação da atribuição? | `fase3_semantica.py`: `s_Atribuicao` 468 → `armazenar` 377 |
| Onde a função (receita) é feita? | verifica: `assinatura` 392 (1ª passada), `corpo_receita` 420, `chamada` 633, `argumentos_receita` 666 · traduz: `fase4_gerador_llvm.py:receita` 193, `chamada` 471 |
| `quando` / `durante` / `conte` / `basta` | fase 3: `s_Condicional` 503, `s_Durante` 516, `s_Conte` 523, `s_Interrupcao` 543 · fase 4: 303, 326, 339, 376 |
| `mostre`, `pegue_inteiro` (nativas) | fase 3: `NATIVAS` 25, `nativa` 694 · fase 4: `nativa` 495 → `ambiente_execucao.py:rotinas` 43 |
| `v@i`, `p:c` | fase 3: `seletores` 568 · fase 4: `endereco` 415 → `@__qp_indice` (`ambiente_execucao.py` 186) |
| Curto-circuito / aritmética | fase 4: `_logica` 577, `_aritmetica` 642, `_comparar` 618 · fase 3: `_aritmetica` 846, `_calcula` 974 |
| Onde fica o `main` da IR? Globais? Locais? | fase 4: `principal` 180, `gerar` 134, `alocar` 119 (`alloca` ou heap) |
| Erros na saída padrão? Executável? | `quipo.py`: `print(m)` 125, `return 1` 127, `gerar_executavel` 89 (clang), `sys.stdout.write(ir)` 143 · execução: `ambiente_execucao.py:falha` 53 |
| Como os testes funcionam? | `testar.py:testar` 37 · mapa geral: `docs/mapa_do_codigo.md` |

## Números para citar

| Nível | Corretos | Léxicos | Sintáticos | Semânticos | Total |
|---|---|---|---|---|---|
| Iniciante | 8 | 4 | 4 | 14 | 30 |
| Intermediário | 8 | 4 | 5 | 7 | 24 |
| Avançado | 10 | 4 | 5 | 16 | 35 |
| **Total** | **26** | **12** | **14** | **37** | **89** |

**Ponto extra:** cada nível tem **3 ou mais corretos e 3 ou mais de cada tipo de erro**. Entre os corretos, 4 param com erro de execução de propósito (divisão por zero, índice, `exige`, faixa). **27 regras semânticas (S1–S27)**, cada uma marcada no código; **4 fases** + clang; `testar.py`: **89 exemplos, 0 falha(s)**. Saída: código 0 (ok, imprime a IR), 1 (erro léxico/sintático/semântico com a linha), 2 (erro interno).
