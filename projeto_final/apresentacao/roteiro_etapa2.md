# Roteiro da apresentação da Etapa 2: desenvolvimento do compilador Quipo

Compiladores, DC/UFPI, Prof. Glauber Dias Gonçalves.
Dupla: **Maria Eduarda Farias Gomes** e **Pedro Henrique Coelho Mendes**.
Apresentação em 01/12 ou 03/12; entrega do ZIP no SIGAA em 04/12.

A Etapa 2 vale 6,0: seis itens de 1,0 cada (a até f). Os dois precisam estar presentes e saber
explicar o compilador inteiro. Por isso cada um deve ensaiar também a parte do outro: o professor
pode perguntar a qualquer um "onde isso é feito?" ou "onde está declarado isso?".

O compilador segue a **especificação entregue** no SIGAA (`especificacao/Especificacao_Quipo.pdf`,
28 páginas, com `conforme`, `muda`, `garante` e fatias). Ela é o contrato: as mensagens de erro que
ela cita saem com o mesmo texto.

Situação conferida em 02/12 (Python 3.14.6 do Homebrew e Python 3.9.6 de `/usr/bin/python3`, Apple
clang 21): `python3 testar.py` deu **128 exemplos, 0 falha(s)**. Todos os passos do `./demo.sh`
foram executados e as saídas mostradas aqui são as reais (completas em
`apresentacao/demo_saidas.txt`).

**Material da apresentação:** `apresentacao/cola.pdf` (uma página: ordem, quem fala, comandos,
"onde está cada coisa" e números) e o script `compilador/demo.sh`, que roda cada demonstração com
um número: `./demo.sh 4` roda o passo D4. Nada precisa ser digitado ou colado ao vivo.

**Ponto extra ("fazer 3 exemplos"):** em **cada nível** há pelo menos **3 corretos** e pelo menos
**3 de cada tipo de erro** (léxico, sintático, semântico). Tabela na seção 2.8 e no `README.md` do
compilador, seção 4.

Os caminhos são relativos a `projeto_final/compilador/`. Os números de linha foram conferidos com
`grep -n` em 02/12; se o código mudar, procure pelo nome: `grep -n "def conforme" *.py`.

---

## 0. Antes de entrar na sala (15 minutos antes)

**Apresentar da pasta do clone do repositório, no disco interno:**

```
cd ~/Projetos/Compiladores
git pull
cd projeto_final/compilador
```

O `git pull` garante a última versão da `main` (a do GitHub). As correções pedidas pelo professor
depois da apresentação são feitas nesta mesma pasta, que é a que entra no ZIP. Depois:

1. Conferir a pasta: `ls demo.sh quipo` deve listar os dois.
2. Abrir o **Terminal**, aumentar a fonte (`Cmd +` três vezes) e, na pasta da cópia, rodar
   `./demo.sh 0` (confere `python3` e `clang` e lista os passos e os testes com nome) e `python3 testar.py`, conferindo a
   última linha: `Total: 128 exemplos, 0 falha(s).` (cerca de 30 s).
3. Abrir no editor (VS Code ou outro), a partir desta pasta, só estas abas, nesta ordem:
   `README.md`, `gramatica/QuipoLexer.g4`, `gramatica/QuipoParser.g4`, `docs/regras.md`,
   `docs/traducao.md`, `quipo.py`, `fase3_semantica.py`, `fase4_gerador_llvm.py`,
   `ambiente_execucao.c` e `docs/mapa_do_codigo.md`. O resto se abre na hora com `Cmd+P`.
4. Deixar abertos, para o plano B: `apresentacao/cola.pdf`, este roteiro em PDF e
   `apresentacao/demo_saidas.txt` (saída real de todos os passos).
5. Cuidado com o zsh do macOS: no terminal interativo, `#` **não** é comentário. Os comandos da
   seção 3 não têm comentários na mesma linha; não acrescente.
6. No editor, `Cmd+P` abre arquivo pelo nome e `Cmd+Shift+O` leva à função. No terminal,
   `grep -n "def conforme" *.py` mostra arquivo e linha de qualquer função, e
   `grep -nw S23 fase3_semantica.py` acha uma regra semântica.

**Como usar o `demo.sh`:** `./demo.sh N` roda só o passo N (sem pausa) e volta ao prompt, então dá
para alternar entre o editor e o terminal. `./demo.sh` sem número roda os passos 1 a 11 em
sequência, parando em "Enter para continuar"; `./demo.sh 6-` faz o mesmo a partir do passo 6. O
passo 12 (programa pedido na hora) só roda com `./demo.sh 12`. Cada passo mostra o comando antes
de executá-lo (o professor vê exatamente o que rodou), o código de saída e linhas `>>` com o que
apontar. Os arquivos temporários ficam em `/tmp/quipo_demo_sh` e são apagados no fim. Funciona de
qualquer pasta (`~/Projetos/Compiladores/projeto_final/compilador/demo.sh 4` também serve).

**Testes com nome:** cada passo e cada erro de cada nível também tem um nome, para escolher na hora
o que o professor pedir: `./demo.sh erro-sintatico` (= passo 7), `./demo.sh avancado-erro-lexico`,
`./demo.sh iniciante` (acerto e os quatro tipos de erro do nível, em sequência, com "Enter para
continuar" entre eles). Maiúsculas, acentos, `_` e espaço não importam (`./demo.sh erro sintatico`
e `./demo.sh "Erro Sintático"` também servem), e vários nomes rodam um depois do outro, também com
pausa entre eles. `./demo.sh lista` mostra todos os nomes; `./demo.sh exemplo
exemplos/avancado/ok/05_recursao` mostra e roda qualquer um dos 128 exemplos.

| Nome | O que mostra | Item |
|---|---|---|
| `ambiente` (passo 0) | confere `python3` e `clang` e lista passos e nomes | — |
| `entrada-padrao` | o fonte vem da entrada padrão (`./quipo arquivo` é recusado) | c.I |
| `ir` (4) · `saida-padrao` (5) | IR impressa · erro na saída padrão, código 1 | b, c.II, c.III |
| `erro-lexico` (6) · `erro-sintatico` (7) · `erro-semantico` (8) | um passo de cada tipo de erro | d, e, f |
| `varios-erros` (9) · `erro-execucao` (10) | sem cascata · `exige`, faixa, pilha esgotada | f |
| `todos` (11) · `pedido` (12) | `testar.py` · programa pedido na hora | fechamento |
| `iniciante` · `intermediario` · `avancado` | o nível inteiro: acerto + léxico + sintático + semântico + execução | d, e, f |
| `NIVEL-acerto` | o programa correto do nível (passos 1, 2 e 3) | d, e, f |
| `NIVEL-erro-lexico`, `-erro-sintatico`, `-erro-semantico`, `-erro-execucao` | um exemplo daquele erro no nível (troque NIVEL por `iniciante`, `intermediario` ou `avancado`) | d, e, f |
| `iniciante-operadores` · `avancado-escopo` | relacionais, lógicos e precedência · globais, locais e constantes | d · f |

Os exemplos de cada nome: iniciante `%` no lugar de `resto` · comparação encadeada · real em
inteiro · divisão por zero; intermediário `&&` · bloco sem `>>` · condição não lógica · índice fora
da faixa; avançado `:=` · parâmetros entre parênteses · receita usando global declarada depois
dela (escopo) · `exige` não atendido. Apelidos: `sintaxe` = `erro-sintatico`, `escopo` =
`avancado-escopo`, `operadores` = `iniciante-operadores`, `NIVEL-ok` = `NIVEL-acerto`,
`NIVEL-sintatico` = `NIVEL-erro-sintatico`.

| Passo | O que mostra | Item |
|---|---|---|
| 1 | iniciante correto: todos os tipos e operadores, com entrada | d |
| 2 | intermediário correto: `durante`, `quando`, `conte`, `conforme`, `basta` | e |
| 3 | avançado correto: `muda`, `exige`/`garante`, fatia e `conforme` em receita | f |
| 4 | IR de um programa pequeno: faixa, curto-circuito, `exige`, estouro | b, c.III |
| 5 | o erro de compilação vai para a saída padrão, código 1, nada gerado | c.II |
| 6 | erros léxicos (todos listados) | d |
| 7 | erros sintáticos (para no primeiro) | e |
| 8 | erro semântico | f |
| 9 | vários erros semânticos de uma vez, sem cascata | f |
| 10 | erros de execução: `exige`, faixa, pilha esgotada; vão para a saída de erro | f |
| 11 | `python3 testar.py` | fechamento |
| 12 | extra: programa pedido na hora | — |

---

## 1. Divisão do tempo (cerca de 15 minutos)

| Tempo | Quem | Item do enunciado | Passos | O que aparece |
|---|---|---|---|---|
| 0:00–1:00 | Maria Eduarda | abertura | — | o que é a Quipo e o caminho das fases (README) |
| 1:00–4:00 | Maria Eduarda | **a)** regras léxicas, sintáticas e semânticas | — | `QuipoLexer.g4`, `QuipoParser.g4`, `docs/regras.md`, `fase3_semantica.py` |
| 4:00–6:30 | Pedro | **b)** tradução da árvore para LLVM IR | 4 | `docs/traducao.md`, `fase4_gerador_llvm.py`, IR ao vivo |
| 6:30–8:30 | Pedro | **c)** linha de comando e README | 5 | `quipo.py`, erros na saída padrão, `README.md` |
| 8:30–10:30 | Maria Eduarda | **d)** exemplos iniciantes | 1, 6 | executa um correto, mostra erros léxicos |
| 10:30–12:00 | Pedro | **e)** exemplos intermediários | 2, 7 | executa um correto, mostra erros sintáticos |
| 12:00–14:00 | Maria Eduarda | **f)** exemplos avançados | 3, 8, 9, 10 | receitas com `muda`, contratos e fatia; erros semânticos; erros de execução |
| 14:00–15:00 | Pedro | fechamento + ponto extra | 11 | `python3 testar.py`: 128 exemplos, 0 falhas; tabela 3+ por tipo e nível |

Se o professor interromper com perguntas, cortar primeiro o passo 9 e a segunda metade do passo 3
(o `conforme` do exemplo 13); o resto cobre os itens que valem nota.

---

## 2. Roteiro detalhado

O texto entre aspas é a **fala sugerida**: não precisa decorar, mas vale ler em voz alta uma vez
com cronômetro.

### 2.1 Abertura (Maria Eduarda, 1 min)

**Abrir:** `README.md`, o diagrama do topo.

**Fala:** "A Quipo é uma linguagem em português para processamento de dados: lê números e textos, guarda
em fileiras e fichas, acumula, compara e imprime. Ela junta a parte numérica do Fortran (fileira
com faixa de índices escolhida, reduções como `soma_de` e `media_de`, controle de casas
decimais) com a segurança do Ada (tipos com faixa de valores, `conforme` que precisa cobrir todos
os casos, parâmetros `muda`, contratos `exige` e `garante`). O compilador foi escrito em Python,
com o ANTLR 4 para o léxico e o sintático, e gera LLVM IR, que o clang transforma em executável."

**Mostrar:** a linha
`programa.qpo ─▶ léxico (ANTLR) ─▶ sintático (ANTLR) ─▶ semântico ─▶ LLVM IR ─▶ clang ─▶ executável`
e dizer que cada seta é um arquivo `faseN_*.py`.

**Abrir:** `quipo.py`, função `compila_fonte` (linha 67): "a função que liga as fases 1 a 3 tem uma
chamada por fase e para na primeira que tiver erro; a fase 4, `Gerador().programa` (linha 92), só
roda se não houver erro, e o clang vem depois, em `gera_executavel` (linha 155)".

```python
fluxo = fase1_lexica.tokens(fonte)
erros = fase1_lexica.erros_lexicos(fluxo)
...
arvore, erros = fase2_sintatica.analisa(fluxo)
...
sem = Analisador()
sem.programa(arvore)
```

### 2.2 Item a) Regras léxicas, sintáticas e semânticas (Maria Eduarda, 3 min)

**Abrir:** `gramatica/QuipoLexer.g4`.

**Mostrar e falar:**
- Linhas 15–58: palavras reservadas, **antes** de `ID` (linha 98). "O ANTLR escolhe o lexema mais
  longo e, no empate, a regra escrita primeiro (Aho, seção 3.5.3). Por isso `conte` é palavra
  reservada e `contador` é nome."
- Linhas 120–140: os fragmentos de letra (`A_ : [aAáàâãäÁÀÂÃÄ]`). "As palavras reservadas não
  distinguem acento nem maiúscula: `até`, `ATE` e `ate` são o mesmo token. A exceção é o `é`
  (linha 23), que sem acento se escreve `eh`, porque `e` é um nome livre."
- Linhas 93, 97, 102–104 e 112: `ERRO_CIENTIFICO`, `ERRO_TEXTO`, `ERRO_SIMBOLO` (`== != && || ; %
  ...`) e `ERRO_CARACTERE`. "Reconhecemos os símbolos de outras linguagens só para dar erro léxico
  com a correção."
- Linhas 108–110: `NL` (a quebra de linha encerra a sentença), comentário `#` e espaços descartados
  com `-> skip`.

**Abrir:** `gramatica/QuipoParser.g4`.

**Mostrar e falar:**
- Linhas 12–14: `programa : NL* ( item ( NL+ item )* )? NL* EOF`. Não existe função principal: as
  sentenças do arquivo são executadas de cima para baixo.
- Linhas 50–60: as nove sentenças (`declaracao | atribuicao | chamada | condicional | conforme |
  durante | conte | interrupcao | retorno`); `bloco` (linhas 44–46) sempre entre `<<` e `>>`.
- Linhas 141–197: **a escada de precedência**, da mais fraca (`ou`, linha 145) para a mais forte
  (`primaria`, linha 187), como expressão/termo/fator do livro (seções 2.2.6 e 4.1.2), sem recursão
  à esquerda (seção 4.3.3). `igualdade` e `relacional` (linhas 158–164) usam `?`: não associativos,
  `a < b < c` é erro. `potencia : posfixa ( POTENCIA unaria )?` (linha 180) associa à direita.

**Abrir:** `docs/regras.md`, seção 3. "As regras semânticas são 31, de S1 a S31: escopo, tipos,
expressões estáticas, atribuição, controle, receitas e chamadas. Cada uma cita a seção da
especificação de onde sai e o método que a verifica."

**Mostrar** que cada regra está no código (no terminal):

```
grep -nw S23 fase3_semantica.py
```

Depois, abrir `fase3_semantica.py`, método `conforme` (linha 609), com a docstring `Regra S23`:
"os valores dos `sendo` são calculados na compilação; dois que se cruzam são erro; sem `contrario`,
o compilador ordena as faixas e confere se cobrem o tipo inteiro".

**Frase-chave:** "A análise semântica percorre a árvore uma vez, na ordem do texto, porque na
especificação tudo é declarado antes de ser usado. Ela anota cada nó com o tipo e, quando dá, com o
valor calculado, e não para no primeiro erro: junta todos. Uma expressão que já deu erro recebe o
tipo `ERRO` (`tipos.py`, linha 52), que não gera mensagem nova."

### 2.3 Item b) Tradução da árvore para LLVM IR (Pedro, 2 min 30 s)

**Abrir:** `docs/traducao.md`, seções 0 a 2. "Para cada construção da linguagem, a tabela diz que
IR é gerada, como nas seções 6.4, 6.6 e 6.9 do Aho." Apontar três linhas da tabela:
`inteiro → i32`, `fileira A até B de T → [N x T]` com deslocamento `i − A`, e
`variável local → alloca no bloco de entrada` (registro de ativação).

**Fala:** "A IR é montada com a parte `ir` do llvmlite, que é Python puro e vai junto em `vendor/`: ela
representa as instruções como objetos e confere os tipos. As decisões de tradução são todas
nossas, em `fase4_gerador_llvm.py`."

**Executar** `./demo.sh 4` (mostra o `mini.qpo`, compila e imprime a IR) e apontar:
- `qp_confere_inteiro(..., i32 1, i32 12, ..."Mes"..., i32 2)`: a faixa do tipo `Mes`, conferida na
  execução, com a linha 2;
- os blocos `e.dir`/`e.fim` e o `phi`: curto-circuito do `.e.` (`v_logica`, linha 660);
- `@"qr_dobro"(i32 %".8", i32 6)`: a linha da chamada vai como parâmetro escondido, para a mensagem
  do `exige`;
- `llvm.smul.with.overflow.i32`: `n * 2` com detecção de estouro (`binaria`, linha 729);
- `call void @"qp_confere_pilha"()` no início da receita (`receita`, linha 282).

O mesmo passo executa o programa com 7 (`segundo semestre`) e com 13 (`Erro de execução na linha 2:
valor 13 fora da faixa 1 até 12 do tipo 'Mes'`, código 1) e lista `mini` e `mini.ll`.

**Se der tempo**, abrir `fase4_gerador_llvm.py`, método `conte` (linha 429): "início e fim
calculados uma vez; o avanço usa `sadd.with.overflow`, e se estourar o laço termina: `conte i em
2147483646 até 2147483647` funciona".

### 2.4 Item c) Linha de comando e README (Pedro, 2 min)

**Abrir:** `quipo.py`.
- `main` (linha 194), linha 201: `ler_fonte(sys.stdin.buffer.read())`. "I. O fonte vem da
  **entrada padrão**."
- Linhas 204–211: "II. Os erros saem com `print(msg)` (linha 209), na **saída padrão**, no formato
  `Erro léxico|sintático|semântico na linha N: ...`; nada é gerado (`apagar_saidas_antigas`, linha
  187, apaga um executável antigo de mesmo nome) e o código de saída é 1."
- Linhas 221–223 e `gera_executavel` (linha 155): "III. Sem erro, gravamos `nome.ll`, imprimimos a
  IR (`print(ir_texto)`, linha 223) e chamamos `clang -O0 nome.ll ambiente_execucao.c -lm -o nome`."

**Executar** `./demo.sh 5` (prova de que o erro vai para a saída padrão): com `2> /dev/null` a
mensagem continua aparecendo; com `> /dev/null` ela some; o `ls` mostra que não foi gerado `prog`
nem `prog.ll`.

**Mostrar** `fase1_lexica.py` linha 48 (`lexer.removeErrorListeners()`) e `fase2_sintatica.py`
linhas 121–123 (`removeErrorListeners` e `addErrorListener(col)`, com o `Coletor` da linha 103): "o
ANTLR escreveria em stderr, em inglês; trocamos os ouvintes."

**Abrir:** `README.md`: seção 1 (pré-requisitos: Python 3.9+, clang via `xcode-select --install`,
Java só para gerar o parser de novo; nada de `pip`), seção 2 (como compilar e executar) e seção 3
(exemplos de sucesso e de erro léxico, sintático, semântico e de execução). "IV. O README atende o
subitem IV."

### 2.5 Item d) Exemplos iniciantes (Maria Eduarda, 2 min)

**Fala:** "Cada nível tem a pasta `ok/` (programa, entrada `.in` e saída `.esperado`) e a pasta `erro/`. No
iniciante são 11 corretos e 24 com erro: 4 léxicos, 4 sintáticos e 16 semânticos. O `08` tem
todos os tipos (inteiro, real, texto, lógico, fileira, ficha, tipo com faixa) e todos os
operadores; dois corretos param de propósito com erro de execução (`09`, faixa na leitura, e
`11`, divisão por zero)."

**Executar** `./demo.sh 1` (`08_todos_os_tipos_e_operadores`, com entrada e saída) e
`./demo.sh 6` (erros léxicos: `&&`, depois `%` e `==` no mesmo programa, os dois listados, e `1e-6`,
com a mensagem citada na especificação).

**Para mostrar o nível inteiro de uma vez:** `./demo.sh iniciante` (acerto, léxico, sintático,
semântico e execução). **Operadores e precedência:** `./demo.sh operadores`.

**Se pedirem mais erros léxicos do iniciante:** `./demo.sh iniciante-erro-lexico`, ou `./quipo < exemplos/iniciante/erro/01_lexico_operador_porcento.qpo`
(`%`), `02_lexico_texto_sem_fechar`, `04_lexico_igual_duplo` e `24_lexico_ponto_e_virgula`.

### 2.6 Item e) Exemplos intermediários (Pedro, 1 min 30 s)

**Fala:** "Atribuição, condicional e repetição: 11 corretos e 18 com erro (4 léxicos, 6 sintáticos,
8 semânticos). O `08` lê números até a entrada acabar, classifica com `quando` e `contrario
quando`, percorre de trás para frente com `pulando -1`, usa o `conforme` com e sem `contrario` e
encerra um laço com `basta quando`."

**Executar** `./demo.sh 2` e `./demo.sh 7` (erros sintáticos: bloco sem `>>`, com a linha em que o
`<<` foi aberto; `if` de outra linguagem; `x = 5`).

**Para mostrar o nível inteiro de uma vez:** `./demo.sh intermediario`.

**Se pedirem mais erros léxicos do intermediário:** `./demo.sh intermediario-erro-lexico`, ou `exemplos/intermediario/erro/17_lexico_diferente_de_c.qpo`
(`!=`) e `18_lexico_ou_de_c.qpo` (`||`).

### 2.7 Item f) Exemplos avançados (Maria Eduarda, 2 min)

**Fala:** "Receitas com tipos básicos (por valor) e derivados (fileira e ficha por referência), escopo local
e global, recursão, `muda`, `exige` e `garante`, fatias: 15 corretos e 26 com erro (4 léxicos,
5 sintáticos, 17 semânticos)."

**Executar** `./demo.sh 3`: no `10_turma_muda_contratos_e_fatia`, apontar a linha 13 (`exige` e
`garante`), a 29 (`ordena usa muda t é fileira de Aluno`: a receita altera a fileira de quem chamou),
a 48 (`muda` com inteiros, devolvendo dois resultados) e a 70 (fatia `turma@(1 até 2)` passada sem
cópia). No `13_textos_conforme_e_garante`, o `conforme` sem `contrario` cobre a faixa 0 até 10 do
tipo `Nota`.

**Executar** `./demo.sh 8` (argumento texto num parâmetro inteiro), `./demo.sh 9` (vários erros
semânticos de uma vez, cada um com a sua linha, e nenhuma cascata) e `./demo.sh 10` (erros de
execução: `exige` com a linha da chamada, valor fora da faixa, que some com `2> /dev/null` porque vai
para a saída de erro, e recursão sem fim, que para com "pilha esgotada").

**Para mostrar o nível inteiro de uma vez:** `./demo.sh avancado`. **Global e local:**
`./demo.sh escopo` (`06_globais_e_locais`: receita alterando global, local escondendo global,
constantes); o erro de escopo é `./demo.sh avancado-erro-semantico`.

**Se pedirem mais erros léxicos do avançado:** `./demo.sh avancado-erro-lexico`, ou `exemplos/avancado/erro/23_lexico_atribuicao_de_pascal.qpo`
(`:=`), `24_lexico_faixa_com_ponto_ponto.qpo` (`..`) e `25_lexico_escape_invalido.qpo` (`\s`).

### 2.8 Fechamento (Pedro, 1 min)

**Executar** `./demo.sh 11` (roda `python3 testar.py`; cerca de 30 s). Enquanto roda: "o script
compila cada exemplo pela entrada padrão; nos corretos confere que a IR foi impressa, executa com o
`.in`, compara a saída com o `.esperado` e confere o código de saída (0, ou 1 nos de erro de
execução); nos de erro exige código 1 e as mesmas mensagens." Última linha:
`Total: 128 exemplos, 0 falha(s).`

**Falar (ponto extra):** "O senhor disse que daria ponto extra para 3 exemplos. Em **cada nível** há
pelo menos 3 exemplos corretos e pelo menos 3 de **cada tipo de erro**: léxico, sintático e
semântico. Além disso, cada nível tem dois exemplos que compilam e param com erro de execução, e um
com vários erros semânticos." Mostrar a tabela (também no `README.md`, seção 4):

| Nível | Corretos | Léxicos | Sintáticos | Semânticos | Total |
|---|---|---|---|---|---|
| Iniciante | 11 | 4 | 4 | 16 | 35 |
| Intermediário | 11 | 4 | 6 | 8 | 29 |
| Avançado | 15 | 4 | 5 | 17 | 41 |
| **Total** | **37** | **12** | **15** | **41** | **105** |

Mais os 23 programas da especificação (`exemplos/especificacao/ok`), todos com a saída conferida:
128 no total.

**Frase final:** "O mapa `docs/mapa_do_codigo.md` diz, para cada construção, o token, a regra da
gramática, o método que verifica, o método que traduz e a rotina de execução."

---

## 3. Comandos de demonstração à mão (plano B do `demo.sh`)

O `./demo.sh N` roda exatamente os comandos do bloco DN abaixo (com os arquivos numa pasta própria,
`/tmp/quipo_demo_sh`). Use esta seção só se o script não puder ser usado, ou para mostrar um
comando isolado. Todos foram testados no zsh deste Mac. Colar um bloco de cada vez, a partir da
pasta do compilador (`cd ~/Projetos/Compiladores/projeto_final/compilador`).

### Preparação (antes da apresentação)

```
cd ~/Projetos/Compiladores/projeto_final/compilador
python3 --version
clang --version | head -1
D=/tmp/quipo_demo && mkdir -p $D
```

Programas curtos usados nas demonstrações (colar o bloco inteiro de uma vez):

```
cat > $D/mini.qpo <<'FIM'
tipo Mes é inteiro 1 até 12
m é Mes vale pegue_inteiro[]
receita dobro usa n é inteiro dá inteiro exige n >= 0 <<
    devolva n * 2
>>
quando m > 6 .e. dobro[m] < 20 << mostre["segundo semestre"] >>
FIM
cat > $D/varios.qpo <<'FIM'
v é fileira 1 até 3 de real
v@4 recebe 1.0
quando 3 << mostre[1] >>
FIM
cat > $D/cascata.qpo <<'FIM'
a é inteiro vale "x" + 1
b é inteiro vale a * 2
mostre[(a + 1) * b]
FIM
cat > $D/recursao.qpo <<'FIM'
receita f usa n é inteiro dá inteiro <<
    devolva f[n + 1] + 1
>>
mostre["antes"]
mostre[f[1]]
FIM
cat > $D/quadrados.qpo <<'FIM'
v é fileira 1 até 10 de inteiro
conte i em 1 até 10 <<
    v@i recebe i * i
>>
conte i em 1 até 10 <<
    exiba[v@i, " "]
>>
mostre[]
mostre["Soma: ", soma_de[v], "  Média: ", media_de[v]]
FIM
ls $D
```

Se o terminal for fechado, basta repetir o `cd ...` e o `D=/tmp/quipo_demo` (os arquivos continuam lá).

### D1. Iniciante, correto: todos os tipos e operadores (item d)

```
cat -n exemplos/iniciante/ok/08_todos_os_tipos_e_operadores.qpo
./quipo -o $D/tipos < exemplos/iniciante/ok/08_todos_os_tipos_e_operadores.qpo > /dev/null; echo "código: $?"
$D/tipos < exemplos/iniciante/ok/08_todos_os_tipos_e_operadores.in
```

Saída (início e fim):
```
código: 0
soma: 40  diferença: 20  produto: 60
divisão: 7.50  quociente: 7  resto: 2
potência: 1024  troca de sinal: -30  -2 ^ 2 = -4
...
raiz da altura: 1.285  arredondada: 2  absoluto: 30
```

### D2. Intermediário, correto: durante, quando, conte, conforme e basta (item e)

```
cat -n exemplos/intermediario/ok/08_leitura_conforme_e_basta.qpo
./quipo -o $D/inter < exemplos/intermediario/ok/08_leitura_conforme_e_basta.qpo > /dev/null; echo "código: $?"
$D/inter < exemplos/intermediario/ok/08_leitura_conforme_e_basta.in
```

```
lidos: 7
17 é ímpar
-15 é negativo e ímpar
...
120: outro
mês 1: verão
posições antes do primeiro valor > 50: 4
```

### D3. Avançado, correto: muda, contratos, fatia e conforme (item f)

```
cat -n exemplos/avancado/ok/10_turma_muda_contratos_e_fatia.qpo
./quipo -o $D/turma < exemplos/avancado/ok/10_turma_muda_contratos_e_fatia.qpo > /dev/null; echo "código: $?"
$D/turma < exemplos/avancado/ok/10_turma_muda_contratos_e_fatia.in
cat -n exemplos/avancado/ok/13_textos_conforme_e_garante.qpo
./quipo -o $D/conceito < exemplos/avancado/ok/13_textos_conforme_e_garante.qpo > /dev/null; echo "código: $?"
$D/conceito < exemplos/avancado/ok/13_textos_conforme_e_garante.in
```

```
Bia: 9.0 aprovado
Davi: 8.5 aprovado
Ana: 7.5 aprovado
Caio: 4.0 reprovado
média da turma: 7.25
média dos 2 melhores: 8.75
6! = 720
17 = 5 x 3 + 2
chamadas de fatorial: 6  taxa: 0.10
...
Ana A verdade verdade
Zé C mentira mentira
Carla D mentira mentira
mentira 4 verdade
```

### D4. A IR impressa pelo compilador (itens b e c.III)

```
cat -n $D/mini.qpo
./quipo -o $D/mini < $D/mini.qpo | head -71
ls $D/mini*
echo 7 | $D/mini
echo 13 | $D/mini; echo "código: $?"
```

A IR completa aparece sem o `head`; ela também fica gravada em `$D/mini.ll`. Com 7: `segundo
semestre`; com 13: `Erro de execução na linha 2: valor 13 fora da faixa 1 até 12 do tipo 'Mes'` e
código 1.

### D5. O erro de compilação vai para a saída padrão (item c.II)

```
./quipo -o $D/prog < exemplos/iniciante/erro/05_sintatico_atribuicao_com_igual.qpo 2> /dev/null; echo "código: $?"
./quipo -o $D/prog < exemplos/iniciante/erro/05_sintatico_atribuicao_com_igual.qpo > /dev/null; echo "código: $?"
ls $D
```

A 1ª linha mostra `Erro sintático na linha 4: '=' só compara; a atribuição é feita com recebe (x
recebe 5)` e `código: 1`; a 2ª mostra só `código: 1`; o `ls` não tem `prog` nem `prog.ll`.

### D6. Erros léxicos (item d)

```
cat -n exemplos/intermediario/erro/01_lexico_e_comercial.qpo
./quipo < exemplos/intermediario/erro/01_lexico_e_comercial.qpo
printf 'a é inteiro vale 5 %% 2\nquando a == 1 << mostre[a] >>\n' | ./quipo
printf 'x é real vale 1e-6\n' | ./quipo
```

```
Erro léxico na linha 5: '&&' não existe na Quipo; use .e.
Erro léxico na linha 1: '%' não existe na Quipo; use resto
Erro léxico na linha 2: '==' não existe na Quipo; use = para comparar
Erro léxico na linha 1: '1e-6' não existe; escreva o real por extenso (0.000001)
```

### D7. Erros sintáticos (item e)

```
cat -n exemplos/intermediario/erro/03_sintatico_bloco_sem_fechar.qpo
./quipo < exemplos/intermediario/erro/03_sintatico_bloco_sem_fechar.qpo
./quipo < exemplos/intermediario/erro/16_sintatico_if_de_outra_linguagem.qpo
printf 'x é inteiro vale 1\nx = 5\n' | ./quipo
```

```
Erro sintático na linha 5: o programa terminou antes do esperado: o bloco aberto com '<<' na linha 3 não foi fechado com '>>'
Erro sintático na linha 3: 'if' não existe; use quando c << ... >>
Erro sintático na linha 2: '=' só compara; a atribuição é feita com recebe (x recebe 5)
```

### D8. Erro semântico (item f)

```
cat -n exemplos/avancado/erro/07_semantico_tipo_de_argumento.qpo
./quipo < exemplos/avancado/erro/07_semantico_tipo_de_argumento.qpo
```

```
Erro semântico na linha 10: o parâmetro 'n' de 'repete' é inteiro, mas o argumento é texto
```

### D9. Vários erros semânticos de uma vez e nenhuma cascata

```
./quipo < $D/varios.qpo
./quipo < $D/cascata.qpo
./quipo < exemplos/avancado/erro/22_semantico_varios_erros.qpo
```

```
Erro semântico na linha 2: índice 4 fora da faixa 1 até 3 da fileira 'v'
Erro semântico na linha 3: a condição precisa ser lógica (um número não é verdadeiro nem falso)
Erro semântico na linha 1: não existe concatenação de texto; use mostre["total: ", n]
Erro semântico na linha 2: 'calcula' é chamada antes de ser declarada
Erro semântico na linha 5: 'n' é parâmetro só de leitura; declare-o com muda ou copie para uma local
Erro semântico na linha 7: a receita 'media' tem dá mas nenhum devolva
...
Erro semântico na linha 16: devolva só pode aparecer dentro de uma receita
```

No `cascata.qpo`, as linhas 2 e 3 usam `a`, mas só a linha 1 tem erro: `a` ficou com o tipo `ERRO`.

### D10. Erros de execução

```
./quipo -o $D/raiz < exemplos/avancado/ok/08_erro_execucao_exigencia.qpo > /dev/null
$D/raiz < exemplos/avancado/ok/08_erro_execucao_exigencia.in; echo "código: $?"
./quipo -o $D/faixa < exemplos/avancado/ok/09_erro_execucao_faixa.qpo > /dev/null
$D/faixa; echo "código: $?"
$D/faixa 2> /dev/null
./quipo -o $D/recursao < $D/recursao.qpo > /dev/null
$D/recursao; echo "código: $?"
```

```
4
10
Erro de execução na linha 13: exigência de 'raiz_inteira' não atendida
código: 1
a = 70
Erro de execução na linha 5: valor 120 fora da faixa 0 até 100 do tipo 'Percentual'
código: 1
a = 70
antes
Erro de execução: pilha esgotada (recursão sem fim ou profunda demais)
código: 1
```

### D11. Todos os testes

```
python3 testar.py
```

Última linha: `Total: 128 exemplos, 0 falha(s).` (se alguém acrescentar exemplos o total muda; o
que importa é `0 falha(s)`). Para um nível só: `python3 testar.py avancado`.

### D12. Se o professor pedir um programa na hora

Exemplo pronto: fileira de 10 elementos com os quadrados de 1 a 10.

```
cat -n $D/quadrados.qpo
./quipo -o $D/quadrados < $D/quadrados.qpo > /dev/null; echo "código: $?"
$D/quadrados
```

```
código: 0
1 4 9 16 25 36 49 64 81 100 
Soma: 385  Média: 38.50
```

**Qualquer exemplo à mão** (plano B dos testes com nome): de `erro/`, `./quipo <
exemplos/<nível>/erro/<nome>.qpo`; de `ok/`, `./quipo -o $D/prog < exemplos/<nível>/ok/<nome>.qpo >
/dev/null && $D/prog < exemplos/<nível>/ok/<nome>.in` (sem o `< ....in` se não houver `.in`). A
saída certa está no `.esperado` ao lado.

Para escrever outro programa ao vivo: `cat > $D/novo.qpo <<'FIM'`, colar o programa, uma linha só
com `FIM`, e então `./quipo -o $D/novo < $D/novo.qpo > /dev/null && $D/novo`. Se o programa lê
dados: `echo "1 2 3" | $D/novo`. Para mostrar a IR: `less $D/novo.ll` (`q` sai).

**O que o professor pode tentar, e o que acontece:**

| Ele escreve | O compilador responde |
|---|---|
| sintaxe de C/Python (`x = 5`, `if`, `print(x)`, `v[1]`, `{ }`, `;`, `&&`, `%`) | erro léxico ou sintático com a forma certa da Quipo |
| variável não declarada, nome repetido, real em inteiro, texto + número | erro semântico com a linha (todos de uma vez) |
| receita chamada antes de declarada, argumento errado, parâmetro alterado sem `muda` | erro semântico, com a sugestão |
| `conforme` sem cobrir tudo, `conte` de 10 até 1 sem `pulando -1` | erro semântico (regras do Ada) |
| `50000 * 50000`, `1 / 0`, `v@11` numa fileira de 1 até 10, com números fixos | erro de **compilação** (expressão estática, S16 e S17) |
| o mesmo com valores lidos da entrada | erro de **execução** com a linha |
| recursão sem caso base | `Erro de execução: pilha esgotada (recursão sem fim ou profunda demais)` |
| laço que nunca termina (`durante verdade` sem `basta`) | o programa roda para sempre, como em qualquer linguagem: `Ctrl+C` |

Casos extremos que podem ser mostrados na hora (conferidos em 02/12):

```
printf 'x é inteiro vale 1\r\nmostre[x]\r\n' | ./quipo -o $D/q > /dev/null && $D/q
printf 'X É INTEIRO VALE 2\nQUANDO x > 1 << MOSTRE["ok"] >>\n' | ./quipo -o $D/q > /dev/null && $D/q
python3 -c 'print("x é inteiro vale " + "(" * 1000 + "1" + ")" * 1000); print("mostre[x]")' | ./quipo -o $D/q > /dev/null && $D/q
```

1ª linha: fim de linha do Windows (imprime `1`); 2ª: palavras reservadas em maiúsculas e o nome `X`
igual a `x` (imprime `ok`); 3ª: 1000 parênteses aninhados (imprime `1`).

Se um erro de compilação aparecer num programa que vocês achavam certo, **leiam a mensagem em voz
alta**: ela diz a regra da especificação que o programa quebrou (por exemplo, a variável do `conte`
não recebe atribuição; parâmetro sem `muda` é só leitura). Isso mostra o compilador funcionando.

---

## 4. Perguntas prováveis do professor

Formato: **pergunta**, resposta curta, `arquivo:função (linha)`.

### 4.1 Visão geral

**1. Onde começa o compilador e onde as fases são chamadas?**
`quipo.py:main` (linha 194) lê o fonte com `ler_fonte` (linha 49) e chama
`compila_com_pilha_grande` (linha 81), que roda `compila_fonte` (linha 67: `fase1_lexica.tokens`,
`fase1_lexica.erros_lexicos`, `fase2_sintatica.analisa`, `Analisador().programa`) e depois
`Gerador().programa` (linha 92). O executável vem de `gera_executavel` (linha 155).

**2. Por que a compilação roda numa thread?**
A análise e a tradução são recursivas sobre a árvore (uma chamada por nível de parênteses ou de
bloco). Um programa muito aninhado estouraria a pilha padrão do Python.
`quipo.py:compila_com_pilha_grande` (linha 81) aumenta o limite de recursão e cria uma thread com
512 MB de pilha; se mesmo assim estourar, dá `Erro sintático na linha N: o programa tem aninhamento
profundo demais (...)`.

**3. Que árvore vocês usam? É uma AST?**
É a árvore sintática do ANTLR (cada nó é um `XxxContext` de `gerado/QuipoParser.py`). Não montamos
uma AST separada: a fase 3 **anota** os nós (`ctx.t`, `ctx.est`, `ctx.sim`, `ctx.rec`) e a fase 4 lê
as anotações. Os níveis da escada sem operador são só repassados (`fase3_semantica.py:passa`, linha
857), então na prática ela funciona como uma árvore decorada.

**4. Vocês usam o Visitor do ANTLR?**
O ANTLR gera `gerado/QuipoParserVisitor.py` (opção `-visitor` em `gerar_parser.sh`), mas o despacho
é feito por um dicionário do tipo do nó para o método, que é a mesma ideia:
`fase3_semantica.py:sentenca` (linha 426) e `expr` (linha 836); `fase4_gerador_llvm.py:sentenca`
(linha 315) e `val` (linha 638). Os métodos têm o nome da regra: `conte` é verificado em
`Analisador.conte` e traduzido em `Gerador.conte`.

**5. Onde está documentado "onde fica cada coisa"?**
`docs/mapa_do_codigo.md`: para cada construção, o token, a regra da gramática, o método de
verificação, o de tradução e a rotina de `ambiente_execucao.c`; e onde nasce cada mensagem de erro.

### 4.2 Análise léxica

**6. Onde o token é reconhecido?**
As regras estão em `gramatica/QuipoLexer.g4`; o ANTLR gera `gerado/QuipoLexer.py`.
`fase1_lexica.py:tokens` (linha 44) normaliza para NFC, cria o lexer, remove o ouvinte de erros
padrão (linha 48) e chama `fluxo.fill()`. `erros_lexicos` (linha 65) percorre os tokens procurando
os tokens de erro.

**7. Como `conte` vira palavra reservada e `contador` vira nome?**
Lexema mais longo: `contador` casa inteiro com `ID`, que é mais longo que `conte`. No empate vence a
regra escrita primeiro, e as palavras reservadas (linhas 15–58) estão antes de `ID` (linha 98).

**8. Onde está a mensagem "'&&' não existe na Quipo; use .e."?**
O token `ERRO_SIMBOLO` (`QuipoLexer.g4`, linhas 102–104) reconhece `== != <> && || ! { } ; := % ..`;
a dica vem da tabela `SUGESTAO_SIMBOLO` (`fase1_lexica.py`, linha 18), usada em `erros_lexicos`.

**9. Por que todos os erros léxicos são listados, e não só o primeiro?**
Os erros léxicos são independentes: um símbolo inválido não muda o significado do resto.
`erros_lexicos` junta todos e a fase 2 nem começa (`quipo.py:compila_fonte`, linhas 70–72).

**10. Como funcionam acentos, maiúsculas e arquivos de Windows?**
Ver a resposta pronta na seção 6 ("maiúsculas e acentos"). Resumo: palavras reservadas pelos
fragmentos do `.g4`; nomes por `tipos.py:normaliza` (linha 8); arquivo por `quipo.py:ler_fonte`
(linha 49: UTF-8 com ou sem BOM, UTF-16, Latin-1, `\r\n` e `\r` viram `\n`).

### 4.3 Análise sintática

**11. Onde a árvore é montada?**
`fase2_sintatica.py:analisa` (linha 118) cria o `QuipoParser` e chama `parser.programa()`. Cada regra
da gramática é um método do parser gerado, que devolve o nó (`ProgramaContext`...) com os filhos.

**12. Como é a precedência na gramática?**
Pela escada de regras em `QuipoParser.g4`, linhas 141–197:
`expr → ou → e → nao → igualdade → relacional → aditiva → mult → unaria → potencia → posfixa → primaria`.
Quanto mais funda a regra, maior a precedência (esquema expressão/termo/fator do livro, seções 2.2.6
e 4.1.2). Em `a + b * c`, o `*` fica num nó `mult` abaixo do `aditiva`, então é feito antes.

**13. E a associatividade?**
`+ - * /` usam repetição `( op x )*` e são calculados da esquerda para a direita. `^` é
`posfixa ( POTENCIA unaria )?` (linha 180): o lado direito chama `unaria`, que pode conter outra
potência, então associa à direita (`2 ^ 3 ^ 2 = 512`). `igualdade` e `relacional` usam `?`:
`a < b < c` é erro sintático com dica. O `-` unário fica acima da potência: `-2 ^ 2 = -4`.

**14. Onde os erros sintáticos são tratados?**
`fase2_sintatica.py:analisa` (linhas 121–123) troca o ouvinte padrão pelo `Coletor` (linha 103).
`Coletor.syntaxError` (linha 109) recebe o primeiro erro, monta a mensagem com `explica` (linha 147;
casos em ordem, com `dica_de_tipo` na linha 258 e `dica_de_escrita` na linha 308) ou com
`fim_do_programa` (linha 131, o `<<` sem `>>`), e para a análise.

**15. Por que a análise sintática para no primeiro erro?**
Depois de um erro sintático o parser precisaria adivinhar como continuar (modo pânico, Aho 4.1.4) e
isso gera mensagens falsas em sequência. Preferimos uma mensagem certa com a correção.

**16. A gramática tem o problema do "else pendente"?**
Não. Todo bloco é delimitado por `<<` e `>>`, então cada `contrario` pertence ao `quando` cujo bloco
acabou de fechar (`condicional`, `QuipoParser.g4`, linhas 97–99).

### 4.4 Análise semântica

**17. Onde está a tabela de símbolos?**
`fase3_semantica.py:Analisador` (linha 162): `self.escopos`, uma pilha de dicionários (`escopos[0]`
é o global), um por escopo, como a tabela encadeada da seção 2.7 do livro. `declara` (linha 204)
insere; `procura` (linha 196) busca do escopo atual até o global. Cada `bloco` (linha 416) e cada
receita empilham um escopo. Os símbolos são `tipos.py:Simbolo` (linha 118) e `Receita` (linha 135).

**18. Onde é verificado o tipo da atribuição?**
`fase3_semantica.py:atribuicao` (linha 522): `alvo` (linha 529) acha o símbolo, `pode_alterar`
(linha 547) rejeita constante, variável do `conte` e parâmetro sem `muda`, `seletores` (linha 1051)
aplica `@` e `:`, e `compativel` (linha 473) compara os tipos. A única conversão implícita é
inteiro → real (S6).

**19. Onde estão os tipos da linguagem?**
`tipos.py`: `Basico` (linha 32; `INTEIRO`, `REAL`, `TEXTO`, `LOGICO` nas linhas 40–43), `ERRO`
(linha 52), `Faixa` (linha 55), `Fileira` (linha 63), `Ficha` (linha 78). No LLVM,
`fase4_gerador_llvm.py:lt` (linha 144) traduz: `i32`, `double`, `i1`, `i8*`, `[N x T]` e
`%"ficha.nome"`.

**20. Como o compilador evita a cascata de erros?**
Uma subexpressão errada recebe o tipo `ERRO` (`tipos.py`, linha 52) e todas as regras ignoram
operandos `ERRO` sem gerar mensagem (por exemplo, `compativel`, linha 478). Uma constante com `fixo
em` inválido fica com o tipo `ERRO` (`declaracao`, linhas 462–465). Demonstração: `./demo.sh 9`.

**21. Uma variável global pode ser usada antes de declarada?**
Não (S1). A mensagem diz a linha da declaração: `'y' é usado antes de ser declarado (linha 2); uma
receita só enxerga as globais declaradas antes dela` (`nao_declarado`, linha 181).

**22. Onde é verificado o `conte`?**
`fase3_semantica.py:conte` (linha 582, Regra S22): limites inteiros, passo estático diferente de
zero, laço que nunca executa com limites estáticos, novo escopo com a variável do laço (que não
recebe atribuição) e o contador de laços para o `basta` (`interrupcao`, linha 654).

**23. Onde são verificadas as chamadas de receita?**
`fase3_semantica.py:chamada` (linha 685) e `argumento_receita` (linha 737): a receita existe e foi
declarada antes, número de argumentos, tipo de cada um, `muda` (variável, posição, campo ou fatia,
de tipo idêntico) e fileira (elemento idêntico; sem faixa aceita qualquer faixa). As nativas ficam
em `nativa` (linha 773).

**24. Onde se verifica `devolva` e a receita sem `devolva`?**
`retorno` (linha 661) confere o valor contra o tipo do `dá`; `decl_receita` (linha 366) acusa receita
com `dá` sem nenhum `devolva` e `garante` sem `dá` (S29, S30).

**25. O que são as expressões estáticas?**
Conceito do Ada (especificação, seção 2): expressão só com literais, constantes e contas. Na fase 3
cada nó recebe `ctx.est` quando o valor pode ser calculado (`e_aritmetica`, linha 927, e `calcula`,
linha 976), com as regras da execução (32 bits). Estouro, divisão por zero e valor ou índice fora da
faixa numa expressão estática são erros de compilação (S16, S17). A fase 4 usa o valor pronto
(`valor_para`, linha 374).

**26. Equivalência de tipos: por nome ou estrutural?**
Ficha é por nome: só a mesma declaração (`t is not p.tipo`, em `argumento_receita`). Fileira é
estrutural: mesmo elemento e mesma faixa (`tipos.py:mesmo_tipo`, linha 109). Livro, seção 6.3.2.

### 4.5 Geração de código (LLVM IR)

**27. Onde fica o `main`?**
`fase4_gerador_llvm.py:programa` (linha 247) cria `define i32 @main()`, traduz os itens do arquivo
na ordem (receitas viram funções `qr_nome` em `receita`, linha 272) e termina com `qp_fim` e
`ret i32 0`.

**28. Como o `conte` vira IR?**
`fase4_gerador_llvm.py:conte` (linha 429): uma `alloca i32` para a variável; início e fim
calculados uma vez; blocos `conte.cond` (`icmp sle`, ou `sge` se o passo é negativo), `conte.corpo`,
`conte.passo` (soma com `sadd.with.overflow`, linha 449; se estourar, o laço termina),
`conte.avanca` e `conte.fim`. O `basta` é um `br` para o `fim` do laço mais interno (`interrupcao`,
linha 481, pilha `self.saidas`).

**29. Onde é feito o curto-circuito?**
`fase4_gerador_llvm.py:v_logica` (linha 660): depois do lado esquerdo, um `br` condicional pula o
lado direito quando o resultado já está decidido; no fim, um `phi` (linha 676) junta os caminhos.
Livro, seção 6.6.2. Ver a IR do `./demo.sh 4` (`e.dir`/`e.fim`).

**30. Como funciona a passagem de parâmetros?**
`fase4_gerador_llvm.py:tipo_param` (linha 263) e `chamada` (linha 506). Básicos sem `muda`: por
valor, copiados para `%n.copia`. Com `muda`: ponteiro para a variável de quem chamou. Ficha: sempre
ponteiro (sem `muda`, quem impede a escrita é a fase 3). Fileira e fatia: descritor `{T*, i32
primeiro, i32 último}`. O último parâmetro é a linha da chamada.

**31. Como se acessa `v@i`? Onde o índice é conferido?**
`fase4_gerador_llvm.py:aplica` (linha 614). Índice estático numa fileira com faixa: o deslocamento
`i − A` é constante (já conferido na compilação). Senão: `call @qp_indice(i, primeiro, último, "v",
linha)` (linha 633), e a comparação `i < lo || i > hi` com a mensagem está em
`ambiente_execucao.c:qp_indice` (linha 81). Depois vem o `getelementptr` (base + deslocamento ×
largura, seção 6.4.3). Ver a seção 6, "ambiente_execucao.c".

**32. Onde está a conversão inteiro → real e a conferência de faixa?**
`fase4_gerador_llvm.py:converte` (linha 380): `sitofp` para real e, se o destino é tipo com faixa,
`qp_confere_inteiro`/`qp_confere_real` (`ambiente_execucao.c`, linhas 58 e 69).

**33. Como o `mostre` vira IR?**
`fase4_gerador_llvm.py:nativa` (linha 533): primeiro calcula todos os argumentos, da esquerda para a
direita; depois chama `qp_mostra_inteiro`/`qp_mostra_real`/`qp_mostra_texto`/`qp_mostra_logico`
(`ambiente_execucao.c`, linhas 254–257) e, no `mostre`, `qp_nova_linha`. Assim um erro num argumento
não deixa a linha pela metade.

**34. Onde o `exige` e o `garante` são conferidos na execução?**
`exige`: `fase4_gerador_llvm.py:receita` (linha 272), na entrada da função, com `falha_se` (linha
198) desviando para `qp_erro_exige(linha_chamada, "nome")`. `garante`: `retorno` (linha 491), que
guarda o valor em `%devolvido`, avalia a condição e desvia para `qp_erro_garante`.

**35. Como os textos ficam na IR?**
Como `i8*` para uma constante UTF-8 terminada em 0 (`fase4_gerador_llvm.py:texto`, linha 132).
Comparação de textos usa `qp_compara_texto` (`strcmp`).

**36. Vocês usaram backpatching?**
Não foi preciso (Aho, seção 6.7). Os blocos de destino são criados como objetos antes de os desvios
serem emitidos (`bloco_novo`), e o LLVM aceita referência a um bloco que aparece depois.

### 4.6 Linha de comando, executável e testes

**37. Onde os erros vão para a saída padrão?**
Compilação: `quipo.py:main`, `print(msg)` (linha 209), `apagar_saidas_antigas` (linha 210) e
`return 1` (linha 211). Os ouvintes do ANTLR que escreveriam em stderr foram removidos
(`fase1_lexica.py`, linha 48; `fase2_sintatica.py`, linha 121). Execução: na saída de erro, como
manda a especificação, por `ambiente_execucao.c:qp_para` (linha 24), que antes esvazia a saída padrão.

**38. Onde o clang é chamado?**
`quipo.py:gera_executavel` (linha 155): `clang -O0 -Wno-override-module programa.ll
ambiente_execucao.c -lm -o nome` e, no macOS, `-Wl,-stack_size,0x10000000` (linha 172). Antes,
`main` grava `nome.ll` (linha 221) e imprime a IR (linha 223). Sem clang, a IR sai assim mesmo e o
código é 2, com a instrução de instalação.

**39. Precisa instalar o ANTLR ou o llvmlite?**
Não. O runtime Python do ANTLR 4.13.2 está em `antlr4/`, os analisadores gerados em `gerado/` e a
parte `ir` do llvmlite em `vendor/llvmlite/`. O Java só é necessário para gerar o parser de novo
depois de mudar um `.g4` (`./gerar_parser.sh`, com `ferramentas/antlr-4.13.2-complete.jar`).

**40. Como o `testar.py` funciona?**
`testar.py:testar` (linha 39) compila cada `.qpo` pela entrada padrão. Em `ok/`, exige código 0 e a
IR impressa, executa com o `.in`, compara a saída (padrão e de erro, juntas) com o `.esperado` e
confere o código de saída do programa (1 se o `.esperado` tem "Erro de execução"). Em `erro/`, exige
código 1 e as mesmas mensagens. Exemplo sem `.esperado`, tempo esgotado e filtro sem exemplos contam
como falha (`main`, linha 77).

### 4.7 Perguntas conceituais (livro do Aho)

**41. Qual a diferença entre análise léxica e sintática? Por que separar?**
A léxica agrupa caracteres em tokens usando expressões regulares (autômatos finitos); a sintática
verifica a estrutura dos tokens com uma gramática livre de contexto (autômato de pilha). Separar
simplifica as duas e isola detalhes do texto (espaços, comentários, acentos). Aho, seção 3.1.

**42. O ANTLR gera que tipo de analisador?**
Descendente, por descida recursiva: cada regra vira um método. O ANTLR 4 usa ALL(*), um LL
adaptativo que olha quantos tokens precisar à frente. A gramática não tem recursão à esquerda (a
escada usa repetição `*`). Aho, seção 4.4.

**43. Qual a diferença para um analisador LR?**
O LR (yacc/bison) é ascendente: empilha tokens e reduz pelo lado direito das produções; aceita
recursão à esquerda e uma classe maior de gramáticas. O LL decide a produção olhando à frente, de
cima para baixo. Aho, seções 4.5 a 4.7.

**44. O que é tradução dirigida pela sintaxe no projeto de vocês?**
Atributos nos nós e regras para calculá-los. Na fase 3, o tipo (`ctx.t`) e o valor estático
(`ctx.est`) são **sintetizados** (dos filhos para o pai); o escopo atual, a receita atual e o tipo
sobre o qual age um seletor fazem o papel de atributos **herdados**. A fase 4 é um esquema de
tradução: cada nó emite as instruções da tabela de `docs/traducao.md`. Aho, capítulo 5 e seções 6.4
a 6.6.

**45. Código de três endereços e SSA: o que o LLVM usa?**
O LLVM IR é código de três endereços tipado em forma **SSA**: cada registrador recebe valor uma vez.
As variáveis da Quipo mudam, por isso ficam em memória (`alloca`/`load`/`store`); o `phi` aparece no
curto-circuito e nos laços que iniciam fileiras. Com otimização, o mem2reg do LLVM promoveria as
`alloca` para registradores; usamos `-O0`. Aho, seção 6.2 (6.2.4: SSA).

**46. O que é registro de ativação e onde aparece?**
A área de uma chamada: parâmetros, locais, endereço de retorno. Cada `alloca` do bloco de entrada
reserva espaço nele (`fase4_gerador_llvm.py:local`, linha 206); o back-end do LLVM monta o quadro de
pilha. Por isso a recursão funciona: cada chamada tem as suas variáveis. Globais ficam na área
estática (`@qg_nome`); locais grandes, no heap. Aho, seções 7.1 e 7.2.

**47. Como tratam conversão de tipos?**
Só há coerção de alargamento, inteiro → real (S6), com `sitofp`. Real → inteiro só explicitamente,
com `inteiro_de` ou `arredonde` (que acusam estouro). Aho, seção 6.5.2.

**48. Por que gerar código intermediário em vez de assembly?**
Separa a parte que depende da linguagem da que depende da máquina: o LLVM faz a seleção de
instruções e a alocação de registradores, e o mesmo `.ll` serve para ARM (este Mac) e x86. Aho,
seção 1.2.

---

## 5. Plano B

**Se o clang falhar** (por exemplo, "clang não foi encontrado" depois de uma atualização do macOS):
- Os erros léxicos, sintáticos e semânticos (passos 5 a 9) **não dependem do clang**: continuam
  funcionando e mostram os itens a, c.II, d, e, f.
- Sem clang, o compilador imprime a IR e a grava em `nome.ll` assim mesmo, e termina com código 2
  e a mensagem de instalação. Mostre a IR com `cat $D/mini.ll`.
- Conferir antes: `xcrun --find clang` deve mostrar `/Library/Developer/CommandLineTools/usr/bin/clang`.
  Se não mostrar, reinstalar com `xcode-select --install` (leva alguns minutos; fazer em casa).

**Se o `python3` do Homebrew falhar**, usar o do sistema (conferido: Python 3.9.6 compila e roda):
```
/usr/bin/python3 quipo.py -o $D/quadrados < $D/quadrados.qpo > /dev/null && $D/quadrados
```

**Se a pasta do clone tiver algum problema**: clonar de novo
(`git clone https://github.com/DudaGomes/Compiladores.git`) ou usar o ZIP da entrega guardado no
pendrive ou na nuvem: descompactar, entrar na pasta `compilador` e rodar `./demo.sh 0` e
`python3 testar.py`. Se o `demo.sh` perder a permissão de execução ao descompactar, rodar
`chmod +x demo.sh quipo` (ou usar `bash demo.sh 4`).

**Se o terminal inteiro falhar (ou não houver tempo)**:
- Abrir `apresentacao/demo_saidas.txt`: tem a saída real de cada passo do `demo.sh` e, no fim, a IR
  completa do `mini.qpo`.
- Mostrar no editor os pares `.qpo`/`.esperado` de cada nível (`exemplos/<nível>/ok/` e `erro/`):
  o `.esperado` de `erro/` é exatamente o que o compilador imprime.
- Seguir as explicações de código da seção 2, que só precisam do editor.

**Se a apresentação for em outro computador**: precisa de Python 3.9+ e clang (Linux:
`sudo apt install python3 clang`). Nada de `pip`. Atenção: o compilador foi testado só no macOS; no
Linux a pilha do executável é a padrão (8 MB), e a recursão funda chega menos longe.

---

## 6. Respostas prontas

**"Por que a especificação de 28 páginas?"** É a que entregamos no SIGAA na etapa 1
(`especificacao/Especificacao_Quipo.pdf`). Durante o trabalho a dupla teve duas versões do documento
(uma mais curta, de 17 páginas); o compilador segue a entregue, porque é ela que o senhor recebeu e
contra a qual o compilador deve ser avaliado. Ela é o contrato: todas as construções dela estão
implementadas (inclusive `conforme`, `muda`, `garante` e fatias), os 23 programas dela estão em
`exemplos/especificacao/ok` com a saída conferida, e as 7 mensagens de compilação e as 12 de
execução que ela cita saem com o mesmo texto.

**"Vocês usaram uma biblioteca pronta para gerar a IR (llvmlite)?"** Só a parte `ir` do llvmlite,
que é Python puro (cerca de 170 KB em `vendor/llvmlite/`, com a licença BSD do projeto em
`vendor/llvmlite/LICENSE`). Ela faz o papel de um "construtor de texto tipado": representa módulo,
funções, blocos e instruções como objetos, confere o tipo dos operandos e imprime a IR. Não otimiza,
não gera código de máquina e não sabe nada da Quipo. O esquema de tradução (que instruções cada
construção gera, onde ficam as variáveis, quais conferências emitir, como ficam os desvios) está
inteiro em `fase4_gerador_llvm.py` e documentado em `docs/traducao.md`. Usamos para evitar erros de
digitação na IR (nomes repetidos, tipos trocados) que só apareceriam no clang. Quem gera o código de
máquina é o clang. (`docs/traducao.md`, seção 0.)

**"O que é o `ambiente_execucao.c`? A IR não é autocontida?"** É a biblioteca de execução, em C,
ligada a todo programa (`quipo.py:gera_executavel` passa os dois arquivos ao clang). A IR só tem as
declarações (`declare`) das funções `qp_*`; por isso `clang programa.ll` sozinho dá "Undefined
symbols". A divisão é: **a IR decide quando conferir** (a chamada a `qp_indice`, o teste do bit de
estouro, o desvio do `exige`) e **o C compara e escreve a mensagem**. Em C ficou o que seria longo
em IR: ler e validar a entrada (`qp_pegue_*`), formatar números (`qp_mostra_real` com `%.*f`),
montar as mensagens com os valores (`qp_para`), as reduções e a pilha. Contas, desvios, verificação
de estouro e chamadas estão na IR. A tabela "onde cada erro de execução é decidido e conferido" está
em `docs/regras.md`, seção 4.

**"Onde o índice é conferido?"** Duas partes: a fase 4 emite `call @qp_indice(i, primeiro, último,
"v", linha)` em `fase4_gerador_llvm.py:aplica` (a chamada está na linha 633), e a comparação está em
`ambiente_execucao.c:qp_indice` (linha 81), que devolve `i − primeiro` ou para o programa com
`índice 11 fora da faixa 1 até 10 da fileira 'notas'`. Índice estático numa fileira com faixa é
conferido na compilação (S17, `fase3_semantica.py:indice`, linha 1110) e não gera chamada.

**"E recursão infinita? Por que 'pilha esgotada' não tem linha?"** Toda receita começa com `call
@qp_confere_pilha()` (`fase4_gerador_llvm.py:receita`, linha 282). A função
(`ambiente_execucao.c:qp_confere_pilha`, linha 365) compara o endereço atual com o fim da pilha,
medido no início do programa (`mede_pilha`, linha 387); quando falta menos de 1 MB, esvazia a saída,
escreve `Erro de execução: pilha esgotada (recursão sem fim ou profunda demais)` e sai com 1, sem
falha de segmentação (como o `Storage_Error` do Ada). Se mesmo assim a pilha estourar, um tratador
de `SIGSEGV`/`SIGBUS` (`pilha_esgotada`, linha 376, só com `write` e `_exit`, que são seguras dentro
de um sinal) escreve a mesma mensagem. Ela não tem linha porque o estouro não é de uma linha do
programa, e sim do tamanho da pilha da máquina. No macOS o executável tem 256 MB de pilha
(`-Wl,-stack_size`, `quipo.py`, linha 172): uma recursão legítima de 500 mil níveis roda. Demonstração:
`./demo.sh 10`.

**"Por que as variáveis locais grandes vão para o heap?"** Cada `alloca` fica no registro de
ativação, e cada chamada recursiva ganha um registro novo. Uma receita com uma fileira local de
2 milhões de reais (16 MB) na pilha esgotaria a pilha em poucos níveis. Por isso
`fase4_gerador_llvm.py:local` (linha 206) põe na pilha só até 64 KB de locais por função
(`LIMITE_PILHA`, linha 72); o resto vai para o heap com `qp_aloca` (`malloc`), e `devolve`
(linha 220) emite `free` antes de cada `ret`, para a memória não crescer a cada chamada. Na IR
aparece `%"v.heap" = call i8* @"qp_aloca"(i64 16000000)` e `call void @"free"(...)`.

**"Por que as locais ficam no bloco de entrada mesmo declaradas dentro de um laço?"** Um `alloca`
dentro do laço reservaria pilha nova a cada volta. No bloco de entrada, o espaço é reservado uma vez
por chamada e a declaração só refaz a inicialização (especificação, Apêndice A, notas de
implementação).

**"Maiúsculas e acentos: `Média` e `media` são o mesmo nome?"** Sim (especificação, seção 2,
Nomes). Palavras reservadas: os fragmentos por letra do `QuipoLexer.g4` (linhas 120–140) aceitam as
variantes, então `ATÉ`, `até` e `ate` são o mesmo token (a exceção é `é`/`eh`, linha 23). Nomes:
`tipos.py:normaliza` (linha 8) tira os acentos (forma NFD sem marcas combinantes) e passa para
minúsculas; `declara` e `procura` (`fase3_semantica.py`, linhas 204 e 196) usam essa forma. A
mensagem de nome repetido explica: `'X' já foi declarado na linha 1 (maiúsculas e acentos não contam:
'X' e 'x' são o mesmo nome)`. Na IR o nome vira ASCII (`fase4_gerador_llvm.py:nome_ir`, linha 88).
O Apêndice A sugere ler tudo como `ID` e consultar uma tabela; os fragmentos dão o mesmo resultado
sem código fora da gramática.

**"Como funciona o `muda`?"** Na fase 3, um parâmetro sem `muda` é só leitura (`pode_alterar`,
linha 547: `'n' é parâmetro só de leitura; declare-o com muda ou copie para uma local`), e o
argumento de um `muda` precisa ser variável, posição, campo ou fatia de tipo idêntico
(`argumento_receita`, linha 737). Na fase 4, o parâmetro `muda` recebe o endereço (`i32*`,
`double*`) em vez do valor (`tipo_param`, linha 263), e quem chama passa o lugar
(`chamada`, linha 506). Exemplo: `exemplos/avancado/ok/10_turma_muda_contratos_e_fatia.qpo`,
linhas 29 e 48.

**"Como o `conforme` confere se cobre tudo?"** `fase3_semantica.py:conforme` (linha 609, S23): os
valores dos `sendo` são calculados na compilação (S15); faixa vazia, valor repetido e valor fora da
faixa do tipo são erros. Sem `contrario`, as faixas são ordenadas e o compilador confere se preenchem
do limite inferior ao superior do tipo (para um `inteiro` comum isso nunca acontece, então o
`contrario` é obrigatório). Na fase 4 (`conforme`, linha 457), cada `sendo` vira um teste (`icmp`,
com `and` para faixas e `or` entre valores) e um desvio.

**"E o `garante` e o `devolvido`?"** `garante` só existe em receita com `dá` e `devolvido` só dentro
dele (S30, `decl_receita`, linha 366). Na execução, cada `devolva` guarda o valor em `%devolvido`,
avalia a condição e, se for falsa, para com `garantia de 'g' não atendida` e a linha do `devolva`
(`fase4_gerador_llvm.py:retorno`, linha 491). O `exige` é conferido na entrada e aponta a linha da
**chamada**, que vai como parâmetro escondido.

**"Como funcionam as fatias?"** `v@(a até b)` só pode ser argumento de nativa ou de parâmetro
`fileira de T` sem faixa, e nada vem depois dela (S28, `fase3_semantica.py:seletores`, linha 1051).
Na fase 4 (`aplica`, linha 614) a fatia não copia nada: é um descritor novo com o ponteiro deslocado
em `a − primeiro` e a faixa `a..b`, depois de `qp_confere_fatia` (`ambiente_execucao.c`, linha 93).
Por isso `primeiro_indice` e `ultimo_indice` de uma fatia dão `a` e `b`, e um `muda` numa fatia
altera a fileira original.

**"Uma constante com o valor do tipo errado quebra o compilador?"** Não: `PI é real fixo em "3.14"`
dá um único erro (`a constante 'PI' é real, mas o valor é texto`), e a constante passa a ter o tipo
`ERRO`, sem erros em cascata nos usos (`exemplos/avancado/erro/26_semantico_constante_tipo_errado.qpo`).

**"E `-2147483648 quociente -1`?"** O `sdiv` do LLVM falha com esse caso. `qp_quociente`
(`ambiente_execucao.c`, linha 108) trata o −1 à parte: acusa estouro; `qp_resto` dá 0.
