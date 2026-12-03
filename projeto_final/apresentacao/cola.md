# Cola da apresentação: compilador Quipo (Etapa 2)

**Antes de entrar:** `cd ~/Projetos/Compiladores && git pull && cd projeto_final/compilador`, depois `./demo.sh 0` e `python3 testar.py` → `Total: 128 exemplos, 0 falha(s).` (cerca de 30 s). **Durante:** `./demo.sh N` ou `./demo.sh NOME` roda um teste e volta ao prompt (um nível inteiro ou vários nomes pausam com Enter). Especificação = a entregue, de 28 páginas.

## Ordem e quem fala (cerca de 15 min)

| Tempo | Quem | Item | Terminal | Abrir no editor |
|---|---|---|---|---|
| 0:00 | Maria Eduarda | abertura | — | `README.md` (diagrama) · `quipo.py` `compila_fonte` 67 |
| 1:00 | Maria Eduarda | **a** regras | — | `QuipoLexer.g4` 15–58, 98, 102–104, 120–140 · `QuipoParser.g4` 12, 50–60, 141–197 · `docs/regras.md` §3 · `fase3_semantica.py` `conforme` 609 |
| 4:00 | Pedro | **b** tradução | `ir` (4) | `docs/traducao.md` §0–2 · `fase4_gerador_llvm.py` `v_logica` 660, `conte` 429 |
| 6:30 | Pedro | **c** linha de comando | `saida-padrao` (5) | `quipo.py` `main` 194 (stdin 201, `print(msg)` 209, IR 223), `gera_executavel` 155 · `README.md` §1–3 |
| 8:30 | Maria Eduarda | **d** iniciante | `iniciante` (1 e os 4 erros) | `exemplos/iniciante` |
| 10:30 | Pedro | **e** intermediário | `intermediario` (2 e os 4 erros) | `exemplos/intermediario` |
| 12:00 | Maria Eduarda | **f** avançado | `avancado` (3 e os 4 erros), `9`, `10` | `exemplos/avancado` |
| 14:00 | Pedro | fechamento + ponto extra | `todos` (11) | tabela abaixo · `docs/mapa_do_codigo.md` |

Passos (`./demo.sh N`): 1 iniciante ok · 2 intermediário ok · 3 avançado ok (`muda`, contratos, fatia, `conforme`) · 4 IR · 5 erro na saída padrão · 6 léxico · 7 sintático · 8 semântico · 9 vários erros sem cascata · 10 erros de execução (`exige`, faixa, pilha esgotada) · 11 `testar.py` · 12 programa na hora. Cortar primeiro o 9 e o fim do 3.

**Nomes (`./demo.sh NOME`; `lista` mostra todos; acento não importa):** `entrada-padrao` · `ir` 4 · `saida-padrao` 5 · `erro-lexico` 6 · `erro-sintatico` 7 · `erro-semantico` 8 · `varios-erros` 9 · `erro-execucao` 10 · `todos` 11 · `pedido` 12 · `iniciante`/`intermediario`/`avancado` = nível inteiro · `NIVEL-acerto`, `NIVEL-erro-lexico`, `-erro-sintatico`, `-erro-semantico`, `-erro-execucao` · `operadores` · `escopo` · `exemplo exemplos/…/nome`.

## Comandos essenciais

```
./quipo -o /tmp/prog < exemplos/iniciante/ok/08_todos_os_tipos_e_operadores.qpo
/tmp/prog < exemplos/iniciante/ok/08_todos_os_tipos_e_operadores.in
printf 'x é inteiro vale 1\nx = 5\n' | ./quipo
grep -n "def conforme" *.py
grep -nw S23 fase3_semantica.py
```

1ª: compila (0 = ok e imprime a IR; 1 = erro de compilação; 2 = erro interno) · 2ª: executa com entrada · 3ª: erro com a linha, na saída padrão · 4ª e 5ª: achar função ou regra.

## Pergunta provável → onde está (arquivo:função linha)

| Pergunta | Onde |
|---|---|
| Onde começa? Fases? | `quipo.py`: `main` 194 → `compila_com_pilha_grande` 81 → `compila_fonte` 67; fase 4 na 92; clang `gera_executavel` 155 |
| Token, palavra reservada, maiúsculas? | `QuipoLexer.g4` 15–58 (antes de `ID` 98), fragmentos 120–140 · `fase1_lexica.py`: `tokens` 44, `erros_lexicos` 65, `SUGESTAO_SIMBOLO` 18 · nomes: `tipos.py:normaliza` 8 |
| Árvore e erro sintático? | `fase2_sintatica.py`: `analisa` 118, `Coletor` 103, `explica` 147, `fim_do_programa` 131 |
| Precedência e associatividade? | `QuipoParser.g4` 141–197 (escada `ou` 145 → `primaria` 187; `potencia` 180 à direita) |
| Tabela de símbolos, escopo? | `fase3_semantica.py`: `Analisador` 162 (`escopos`), `procura` 196, `declara` 204, `bloco` 416 · `tipos.py`: `Simbolo` 118 |
| Tipos? Cascata? | `tipos.py`: `Basico` 32, `ERRO` 52, `Faixa` 55, `Fileira` 63, `Ficha` 78, `mesmo_tipo` 109 · LLVM: `fase4_gerador_llvm.py:lt` 144 |
| Atribuição? `muda`? | fase 3: `atribuicao` 522, `alvo` 529, `pode_alterar` 547, `compativel` 473, `argumento_receita` 737 · fase 4: `tipo_param` 263 |
| Receita (função)? | fase 3: `decl_receita` 366, `chamada` 685, `retorno` 661 · fase 4: `receita` 272, `chamada` 506, `retorno` 491 |
| `conforme`/`conte`/`basta`? | fase 3: `conforme` 609, `conte` 582, `interrupcao` 654 · fase 4: 457, 429, 481 |
| Índice conferido onde? | fase 4: `aplica` 614 (chama `qp_indice` na 633) → `ambiente_execucao.c:qp_indice` 81; estático: fase 3 `indice` 1110 |
| Estático (Ada)? | fase 3: `estatico` 253, `e_aritmetica` 927, `calcula` 976 |
| Pilha esgotada? Heap? | `qp_confere_pilha` (`ambiente_execucao.c` 365), chamado em `receita` 282 · `local` 206, `LIMITE_PILHA` 72 (64 KB), `devolve` 220 (`free`) |
| llvmlite? `ambiente_execucao.c`? | `vendor/llvmlite` (só `ir`, Python puro, BSD) monta a IR; o C confere e escreve as mensagens · `docs/traducao.md` §0 e §3 |

## Números para citar

| Nível | Corretos | Léxicos | Sintáticos | Semânticos | Total |
|---|---|---|---|---|---|
| Iniciante | 11 | 4 | 4 | 16 | 35 |
| Intermediário | 11 | 4 | 6 | 8 | 29 |
| Avançado | 15 | 4 | 5 | 17 | 41 |
| **Total** | **37** | **12** | **15** | **41** | **105** |

**Ponto extra:** cada nível tem **3 ou mais corretos e 3 ou mais de cada tipo de erro**; 2 corretos por nível param com erro de execução de propósito. Mais os **23 programas da especificação** = **128 exemplos, 0 falha(s)**. **31 regras semânticas (S1–S31)**, cada uma marcada no código; **4 fases** + clang. Erros de compilação: saída padrão, código 1; de execução: saída de erro, código 1.
