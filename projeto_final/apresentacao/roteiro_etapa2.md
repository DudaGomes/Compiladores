# Roteiro da apresentação da Etapa 2: desenvolvimento do compilador Quipo

Compiladores, DC/UFPI, Prof. Glauber Dias Gonçalves.
Dupla: **Maria Eduarda Farias Gomes** e **Pedro Henrique Coelho Mendes**.
Apresentação em 01/12 ou 03/12; entrega do ZIP no SIGAA em 04/12.

A Etapa 2 vale 6,0: seis itens de 1,0 cada (a até f). Os dois precisam estar presentes e saber
explicar o compilador inteiro. Por isso cada um deve ensaiar também a parte do outro: o professor
pode pedir a qualquer um "onde a função é feita?" ou "onde está declarado isso?".

Situação conferida antes de escrever este roteiro (01/12): `python3 testar.py` deu
**89 exemplos, 0 falha(s)**, com Python 3.14 (Homebrew), Python 3.9.6 (`/usr/bin/python3`) e
Apple clang 21. Todos os passos do `./demo.sh` (e os mesmos comandos da seção 3) foram executados
e as saídas mostradas aqui são as reais (completas em `apresentacao/demo_saidas.txt`).

**Material da apresentação:** `apresentacao/cola.pdf` (uma página: ordem, quem fala, comandos,
"onde está cada coisa" e números) + o script `compilador/demo.sh`, que roda cada demonstração com
um número: `./demo.sh 4` roda o passo D4. Nada precisa ser digitado ou colado ao vivo.

**Ponto extra ("fazer 3 exemplos"):** em **cada nível** há pelo menos **3 corretos** e pelo menos
**3 de cada tipo de erro** (léxico, sintático, semântico). Tabela na seção 2.8 e no `README.md`,
seção 4.

---

## 0. Antes de entrar na sala (15 minutos antes)

**Primeiro, copiar a pasta para o disco interno e apresentar a partir da cópia.** O HD externo
("HD duda") já desmontou sozinho durante a preparação, e nele o `testar.py` leva de 40 s a quase
2 min (no disco interno, de 15 a 20 s). Conferir que o HD está montado e copiar:

```
ls "/Volumes/HD duda"
rm -rf ~/Desktop/compilador_quipo
cp -R "/Volumes/HD duda/analisador/projeto_final/compilador" ~/Desktop/compilador_quipo
cd ~/Desktop/compilador_quipo
```

A cópia serve só para apresentar: correções pedidas pelo professor depois da apresentação vão para
a pasta original no HD, que é a que entra no ZIP. Depois:

1. Conferir a cópia: `ls ~/Desktop/compilador_quipo/demo.sh` deve existir.
2. Abrir o **Terminal**, aumentar a fonte (`Cmd +` três vezes) e, na pasta da cópia, rodar
   `./demo.sh 0` (confere `python3` e `clang` e lista os passos) e `python3 testar.py`, conferindo a
   última linha: `Total: 89 exemplos, 0 falha(s).`
3. Abrir no editor (VS Code ou outro), **a partir da cópia**, só estas abas, nesta ordem:
   `README.md`, `gramatica/QuipoLexer.g4`, `gramatica/QuipoParser.g4`, `docs/regras.md`,
   `docs/traducao.md`, `quipo.py`, `fase3_semantica.py`, `fase4_gerador_llvm.py` e
   `docs/mapa_do_codigo.md`. O resto se abre na hora com `Cmd+P` e o nome do arquivo.
4. Deixar abertos, para o plano B: `apresentacao/cola.pdf`, este roteiro em PDF e
   `apresentacao/demo_saidas.txt` (saída real de todos os passos).
5. Cuidado com o zsh do macOS: no terminal interativo, `#` **não** é comentário. Os comandos da
   seção 3 não têm comentários na mesma linha; não acrescente.
6. No editor, `Cmd+P` abre arquivo pelo nome e `Cmd+Shift+O` (ou `Cmd+F`) leva à função. No terminal,
   `grep -n "def s_Conte" *.py` mostra arquivo e linha de qualquer função.

**Como usar o `demo.sh`:** `./demo.sh N` roda só o passo N (sem pausa) e volta ao prompt, então dá
para alternar entre o editor e o terminal. `./demo.sh` sem número roda os passos 1 a 12 em
sequência, parando em "Enter para continuar"; `./demo.sh 7-` faz o mesmo a partir do passo 7. O
passo 13 (programa pedido na hora) só roda com `./demo.sh 13`. Cada passo mostra o comando antes
de executá-lo (o professor vê exatamente o que rodou), o código de saída e uma linha `>>` com o que
apontar. Os executáveis ficam em `/tmp/quipo_demo_sh` e são apagados no fim. Funciona de qualquer
pasta (`~/Desktop/compilador_quipo/demo.sh 4` também serve).

---

## 1. Divisão do tempo (cerca de 15 minutos)

| Tempo | Quem | Item do enunciado | Passos | O que aparece |
|---|---|---|---|---|
| 0:00–1:00 | Maria Eduarda | abertura | — | o que é a Quipo e o caminho das fases (README) |
| 1:00–4:00 | Maria Eduarda | **a)** regras léxicas, sintáticas e semânticas | — | `QuipoLexer.g4`, `QuipoParser.g4`, `docs/regras.md`, `fase3_semantica.py` |
| 4:00–6:30 | Pedro | **b)** tradução da árvore para LLVM IR | 4, 5 | `docs/traducao.md`, `fase4_gerador_llvm.py`, IR ao vivo |
| 6:30–8:30 | Pedro | **c)** linha de comando e README | 6 | `quipo.py`, erros na saída padrão, `README.md` |
| 8:30–10:30 | Maria Eduarda | **d)** exemplos iniciantes | 1, 7 | executa um correto, mostra erro léxico |
| 10:30–12:00 | Pedro | **e)** exemplos intermediários | 2, 8 | executa um correto, mostra erro sintático |
| 12:00–14:00 | Maria Eduarda | **f)** exemplos avançados | 3, 9, 10, 11 | receitas com fileira e ficha por referência, erro semântico, erro de execução |
| 14:00–15:00 | Pedro | fechamento + ponto extra | 12 | `python3 testar.py`: 89 exemplos, 0 falhas; tabela 3+ por tipo e nível |

Se o professor interromper com perguntas, cortar primeiro o passo 5 (curto-circuito) e o passo 10;
o resto cobre os itens que valem nota.

---

## 2. Roteiro detalhado

### 2.1 Abertura (Maria Eduarda, 1 min)

**Abrir:** `README.md`, o diagrama do topo.

**Falar:** "A Quipo é uma linguagem em português para processamento de dados: lê números e
textos, guarda em fileiras (vetores) e fichas (registros), acumula, compara e imprime. Tem a parte
numérica do Fortran (fileira com faixa de índices escolhida, reduções prontas como `soma_de` e
`media_de`, controle de casas decimais) e a segurança do Ada (tipos com faixa de valores e
`exige` nas receitas). O compilador foi escrito em Python, com o ANTLR 4 para o léxico e o
sintático, e gera LLVM IR, que o clang transforma em executável."

**Mostrar:** a linha
`programa.qpo ─▶ léxico (ANTLR) ─▶ sintático (ANTLR) ─▶ semântico ─▶ LLVM IR ─▶ clang ─▶ executável`
e dizer que cada seta é um arquivo `faseN_*.py`.

**Abrir:** `quipo.py`, função `compilar` (linha 40): "a função que liga tudo tem uma chamada por fase, quatro no total;
o `if` só interrompe com os erros semânticos, e o clang vem depois, em `gerar_executavel()`".

```python
tokens = fase1_lexica.analisar(texto)
arvore = fase2_sintatica.analisar(tokens)
erros = AnalisadorSemantico().analisar(arvore)
...
return GeradorLLVM().gerar(arvore)
```

### 2.2 Item a) Regras léxicas, sintáticas e semânticas (Maria Eduarda, 3 min)

**Abrir:** `gramatica/QuipoLexer.g4`.

**Mostrar e falar:**
- Linhas 6–36: palavras reservadas (`T_INTEIRO` até `RESTO`), **antes** de `ID` (linha 71). "O ANTLR escolhe o lexema mais longo e, no
  empate, a regra escrita primeiro. Por isso `conte` é palavra reservada e `contador` é nome."
  As formas com e sem acento são o mesmo token (`ATE : 'até' | 'ate'`).
- Linha 39: token `HABITO` (`== != && || ; % ...`). "Reconhecemos os símbolos de outras
  linguagens só para dar erro léxico com a correção."
- Linhas 66–76: literais, `TEXTO_ABERTO` (texto sem fechar), `ID` com letras acentuadas
  (`\p{L}`), comentário `#` descartado com `-> skip`, `NL` (a quebra de linha separa sentenças) e
  `ERRO : .` (qualquer outro caractere vira erro léxico).

**Abrir:** `gramatica/QuipoParser.g4`.

**Mostrar e falar:**
- Linha 5: `programa : NL* ( item ( NL+ item )* )? NL* EOF`. Não existe função principal: as
  sentenças do arquivo são executadas de cima para baixo.
- Linhas 22–40: as oito sentenças. A linha 22 é a regra `sentenca` (`declaracao | atribuicao |
  chamada | condicional | durante | conte | interrupcao | retorno`) e as linhas 23–40 definem cada
  uma (`condicional` na 34, `conte` na 36, `chamada` e `argumento` nas 39–40). Blocos (linha 19)
  sempre entre `<<` e `>>`.
- Linhas 43–54: **a escada de precedência**, da mais fraca (`ou`) para a mais forte (`primaria`),
  como expressão/termo/fator do livro. `igualdade` e `relacional` usam `?` (não associativos:
  `a < b < c` é erro); `potencia : posfixa ( POT unaria )?` associa à direita.

**Abrir:** `docs/regras.md`, seção 3. "As regras semânticas são 27, de S1 a S27: escopo, tipos,
atribuição, expressões, controle, receitas e chamadas."

**Mostrar** que cada regra está no código (no terminal):

```
grep -nE "Regras? S" fase3_semantica.py
```

(lista as docstrings das 27 regras; algumas são marcadas juntas, como `Regras S10, S11 e S12`, ou
num comentário `# S5` na linha exata). Para uma regra específica, `grep -nw S12 fase3_semantica.py`.
Depois, abrir `fase3_semantica.py`, método `s_Conte` (linha 523), com a docstring `Regra S20`.

**Frase-chave:** "A análise semântica faz duas passadas: na primeira registra tipos, fichas,
constantes e as assinaturas das receitas; na segunda verifica as sentenças e os corpos. Por isso
uma receita pode ser chamada antes de ser declarada." (`AnalisadorSemantico.analisar`, linha 60.)

### 2.3 Item b) Tradução da árvore para LLVM IR (Pedro, 2 min 30 s)

**Abrir:** `docs/traducao.md`, seções 1 e 2. "Para cada construção da linguagem, a tabela diz que
IR é gerado, como nas seções 6.4, 6.6 e 6.9 do Aho." Apontar três linhas da tabela:
`inteiro → i32`, `fileira A até B de T → [N x T]` com deslocamento `i − A`, e
`variável local → alloca` (registro de ativação).

**Abrir:** `fase4_gerador_llvm.py`, método `s_Conte` (linha 339). "Os limites são calculados uma
vez; `conte.cond` faz o primeiro teste; `conte.prox` soma o passo em 64 bits para o laço nunca dar
a volta no maior inteiro."

**Executar** `./demo.sh 4` (mostra o `media.qpo`, compila e imprime o começo da IR) e apontar:
- `@g.soma.1 = global double` → variável global na área estática;
- `%v.i.2 = alloca i32` → variável do `conte` na pilha;
- os rótulos `conte.cond.4`, `conte.corpo.5`, `conte.prox.6`, `conte.fim.7`;
- `fadd double` (soma real) e `fdiv double %t21, 0x4024000000000000` (o 10 virou real na compilação).

O mesmo passo executa `echo 1 2 3 4 5 6 7 8 9 10 | .../media`, que imprime `Média: 5.50`, e lista
`media` e `media.ll` (a IR também fica gravada no arquivo).

**Se der tempo**, `./demo.sh 5`: curto-circuito de `.e.` (desvio para `logico.fim` sem avaliar o
lado direito), método `_logica` (linha 577).

### 2.4 Item c) Linha de comando e README (Pedro, 2 min)

**Abrir:** `quipo.py`.
- `ler_fonte` (linha 50): "I. O fonte vem da **entrada padrão**: `sys.stdin.buffer.read()`."
- `main` (linha 113): "II. Os erros saem com `print`, na **saída padrão**, no formato
  `Erro léxico|sintático|semântico na linha N: ...`, e o código de saída é 1."
- `gerar_executavel` (linha 89): "III. Sem erro, gravamos `nome.ll`, o próprio compilador chama
  `clang -O0 nome.ll -o nome -lm` e depois imprime a IR (`sys.stdout.write(ir)`, linha 143)."

**Executar** `./demo.sh 6` (prova de que o erro vai para a saída padrão): com `2> /dev/null` a
mensagem continua aparecendo; com `> /dev/null` ela some.

**Mostrar** no `fase1_lexica.py` linha 38 (`lexer.removeErrorListeners()`) e no
`fase2_sintatica.py` linhas 48–49 (`removeErrorListeners` + `addErrorListener(_Ouvinte())`):
"o ANTLR escreveria em stderr e não separaria léxico de sintático; trocamos os ouvintes."

**Abrir:** `README.md`: seção 1 (pré-requisitos: Python 3.8+, clang via `xcode-select --install`,
Java só para regerar o parser; nada de `pip`, o runtime do ANTLR 4.13.2 está em `antlr4/`),
seção 2 (como compilar e executar) e seção 3 (exemplos de sucesso e de erro léxico, sintático e
semântico). "IV. O README atende o subitem IV."

### 2.5 Item d) Exemplos iniciantes (Maria Eduarda, 2 min)

**Falar:** "Cada nível tem a pasta `ok/` (programa, entrada `.in` e saída `.esperado`) e a pasta
`erro/`. No iniciante são 8 corretos e 22 com erro: 4 léxicos, 4 sintáticos e 14 semânticos.
Os sete primeiros corretos cobrem todos os tipos (inteiro, real, texto, lógico, fileira, ficha, tipo com
faixa) e todos os operadores: `02_operadores_aritmeticos` tem `+ - * / quociente resto ^` e o `-`
unário, `03_relacionais_e_logicos` tem `< <= > >= = ~=` e `.e. .ou. .nao.`, e
`06_entrada_e_utilidades` tem a leitura da entrada. O `08_erro_execucao_divisao` compila, mas
para na execução com divisão por zero e mostra a linha. Os erros também cobrem ficha
(`19`: campo inexistente), entrada (`20`: `pegue_inteiro` numa variável texto) e operadores
(`21`: `<` entre texto e número; `22`: `.nao.` num número)."

**Executar** `./demo.sh 1` (fileiras e reduções, com entrada e saída) e `./demo.sh 7` (erro léxico
`==`, com a correção na mensagem).

**Se pedirem mais erros léxicos do iniciante:** `./quipo < exemplos/iniciante/erro/01_lexico_operador_porcento.qpo`
(`%`), `02_lexico_texto_sem_fechar` e `03_lexico_inteiro_grande` (inteiro maior que 2147483647).

### 2.6 Item e) Exemplos intermediários (Pedro, 1 min 30 s)

**Falar:** "Atribuição, condicional e repetição: 8 corretos, 16 com erro (4 léxicos, 5 sintáticos,
7 semânticos). Os léxicos usam hábitos de C nas condições: `&&`, `%`, `!=` no `durante` e `||` no
`quando`. O `08_erro_execucao_indice` compila, mas o `conte` vai até 6 numa fileira 1 até 5: a
execução para com 'índice 6 fora da faixa' e a linha."

**Executar** `./demo.sh 2` (`02_situacao_alunos`: `quando` encadeado e aninhado dentro de `conte`)
e `./demo.sh 8` (erro sintático: bloco sem `>>`, a mensagem diz em que linha o `<<` foi aberto).

**Se pedirem mais erros léxicos do intermediário:** `exemplos/intermediario/erro/15_lexico_diferente_de_c.qpo`
(`!=` no `durante`) e `16_lexico_ou_de_c.qpo` (`||` no `quando`).

### 2.7 Item f) Exemplos avançados (Maria Eduarda, 2 min)

**Falar:** "Receitas com tipos básicos (por valor) e derivados (fileira e ficha por referência),
escopo local e global, recursão e `exige`: 10 corretos e 25 com erro (4 léxicos, 5 sintáticos,
16 semânticos). Os léxicos são `&&`, `:=` dentro da receita, `..` na faixa do parâmetro fileira e
escape inválido `\s` no texto. O `10_derivados_locais` mostra fileira, ficha e tipo com faixa
declarados como variáveis locais de receitas."

**Executar** `./demo.sh 3` (`03_fileira_e_ficha_por_referencia`: a receita `dobra_todos` altera
a fileira do chamador; `resume` devolve três resultados preenchendo a ficha `Resumo`). O passo
termina com um `grep` no `resumo.ll`: `define void @r.le_valores.1(ptr %a.0.v)`: o parâmetro é um
ponteiro.

**Executar** `./demo.sh 9` (erro semântico: argumento texto num parâmetro inteiro), `./demo.sh 10`
(vários erros semânticos de uma vez, cada um com a sua linha, e nenhuma cascata) e `./demo.sh 11`
(erros de execução: `exige` não atendida, com a linha da chamada, e valor fora da faixa de um tipo).

**Se pedirem mais erros léxicos do avançado:** `exemplos/avancado/erro/23_lexico_atribuicao_de_pascal.qpo`
(`:=`), `24_lexico_faixa_com_ponto_ponto.qpo` (`..`) e `25_lexico_escape_invalido.qpo` (`\s`).

### 2.8 Fechamento (Pedro, 1 min)

**Executar** `./demo.sh 12` (roda `python3 testar.py`). Leva de 15 a 20 s na cópia do disco interno
(no HD externo, de 40 s a quase 2 min). Enquanto roda: "o script
compila cada exemplo pela entrada padrão; nos corretos confere que a IR foi impressa, executa com o
`.in`, compara com o `.esperado` e confere o código de saída (0, ou 1 nos de erro de execução); nos
de erro exige código 1 e as mesmas mensagens." Última linha:
`Total: 89 exemplos, 0 falha(s).`

**Falar (ponto extra):** "O senhor disse que daria ponto extra para 3 exemplos. Em **cada nível** há
pelo menos 3 exemplos corretos e pelo menos 3 de **cada tipo de erro**: léxico, sintático e
semântico. Além disso, cada nível tem um exemplo que compila e para com erro de execução." Mostrar a
tabela (também no `README.md`, seção 4):

| Nível | Corretos | Léxicos | Sintáticos | Semânticos | Total |
|---|---|---|---|---|---|
| Iniciante | 8 | 4 | 4 | 14 | 30 |
| Intermediário | 8 | 4 | 5 | 7 | 24 |
| Avançado | 10 | 4 | 5 | 16 | 35 |
| **Total** | **26** | **12** | **14** | **37** | **89** |

**Frase final:** "O mapa `docs/mapa_do_codigo.md` diz, para cada construção, o token, a regra da
gramática, o método que verifica e o método que traduz."

---

## 3. Comandos de demonstração à mão (plano B do `demo.sh`)

O `./demo.sh N` roda exatamente os comandos do bloco DN abaixo (com os arquivos numa pasta própria,
`/tmp/quipo_demo_sh`). Use esta seção só se o script não puder ser usado, ou para mostrar um
comando isolado. Todos foram testados no zsh deste Mac. Colar um bloco de cada vez, a partir da
pasta do compilador (`cd ~/Desktop/compilador_quipo`, ou a pasta original no HD).

### Preparação (antes da apresentação)

```
cd ~/Desktop/compilador_quipo
python3 --version
clang --version | head -1
D=/tmp/quipo_demo && mkdir -p $D
```

Programas curtos usados nas demonstrações (colar o bloco inteiro de uma vez):

```
cat > $D/media.qpo <<'FIM'
soma é real vale 0
conte i em 1 até 10 <<
    soma recebe soma + pegue_real[]
>>
mostre["Média: ", soma / 10]
FIM
cat > $D/curto.qpo <<'FIM'
x é inteiro vale 5
quando x > 0 .e. x < 10 << mostre["entre 1 e 9"] >>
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

### D1. Iniciante, correto: fileiras e reduções (item d)

```
cat exemplos/iniciante/ok/04_fileiras_e_reducoes.qpo
./quipo -o $D/vendas < exemplos/iniciante/ok/04_fileiras_e_reducoes.qpo > /dev/null; echo "código: $?"
$D/vendas < exemplos/iniciante/ok/04_fileiras_e_reducoes.in
```

Saída esperada (início e fim):
```
código: 0
Total vendido: 73
Produto das vendas: 4665600
Maior: 20  Menor: 3
Média: 10.43 (10.4)
Posições: 7, de 1 até 7
...
seg||qua
mentira verdade
```

### D2. Intermediário, correto: condicional e repetição (item e)

```
cat exemplos/intermediario/ok/02_situacao_alunos.qpo
./quipo -o $D/alunos < exemplos/intermediario/ok/02_situacao_alunos.qpo > /dev/null; echo "código: $?"
$D/alunos < exemplos/intermediario/ok/02_situacao_alunos.in
```

```
1. Ana (9.8, 90%): aprovado com louvor
2. Bruno (7.0, 80%): aprovado
3. Carla (5.5, 100%): recuperação
4. Davi (8.0, 60%): reprovado por falta
5. Eva (3.0, 95%): reprovado
Aprovados: 2 de 5
```

### D3. Avançado, correto: fileira e ficha por referência (item f)

```
cat exemplos/avancado/ok/03_fileira_e_ficha_por_referencia.qpo
./quipo -o $D/resumo < exemplos/avancado/ok/03_fileira_e_ficha_por_referencia.qpo > /dev/null; echo "código: $?"
$D/resumo < exemplos/avancado/ok/03_fileira_e_ficha_por_referencia.in
grep -n "type {\|^define" $D/resumo.ll
```

```
4, -2, 9, 0, 7
menor -2, maior 9, soma 18
8, -4, 18, 0, 14
soma depois de dobrar: 36 (confere: 36)
3:%ficha.Resumo.0 = type { i32, i32, i32 }
8:define i32 @main() {
47:define void @r.le_valores.1(ptr %a.0.v) {
...
```

### D4. Mostrar a IR impressa pelo compilador (itens b e c.III)

```
./quipo -o $D/media < $D/media.qpo | head -45
echo 1 2 3 4 5 6 7 8 9 10 | $D/media
ls $D/media*
```

A IR completa aparece com `./quipo -o $D/media < $D/media.qpo` (sem o `head`); ela também fica
gravada em `$D/media.ll`. Saída do executável: `Média: 5.50`.

### D5. Curto-circuito do `.e.` (item b, opcional)

```
./quipo -o $D/curto < $D/curto.qpo | sed -n '/define i32 @main/,/^}/p'
```

Mostrar: `br i1 %t6, label %logico.prox.7, label %logico.fim.4`. Se `x > 0` for falso, salta
para o fim sem calcular `x < 10`.

### D6. Erros vão para a saída padrão (item c.II)

```
./quipo < exemplos/iniciante/erro/05_sintatico_atribuicao_com_igual.qpo 2> /dev/null; echo "código: $?"
./quipo < exemplos/iniciante/erro/05_sintatico_atribuicao_com_igual.qpo > /dev/null; echo "código: $?"
```

```
Erro sintático na linha 4: para atribuir use 'recebe' (o '=' só compara)
código: 1
código: 1
```
(no segundo comando a mensagem some, porque ela foi para a saída padrão, que foi descartada)

### D7. Erro léxico (item d)

```
cat -n exemplos/iniciante/erro/04_lexico_igual_duplo.qpo
./quipo < exemplos/iniciante/erro/04_lexico_igual_duplo.qpo; echo "código: $?"
```

```
Erro léxico na linha 3: '==' não existe na Quipo: use '=' para comparar
código: 1
```

### D8. Erro sintático (item e)

```
cat -n exemplos/intermediario/erro/03_sintatico_bloco_sem_fechar.qpo
./quipo < exemplos/intermediario/erro/03_sintatico_bloco_sem_fechar.qpo; echo "código: $?"
```

```
Erro sintático na linha 5: fim do programa inesperado: o bloco aberto com '<<' na linha 3 não foi fechado com '>>'
código: 1
```

### D9. Erro semântico (item f)

```
cat -n exemplos/avancado/erro/07_semantico_tipo_de_argumento.qpo
./quipo < exemplos/avancado/erro/07_semantico_tipo_de_argumento.qpo; echo "código: $?"
```

```
Erro semântico na linha 10: o parâmetro 'n' de 'repete' é inteiro, mas o valor é texto
código: 1
```

### D10. Vários erros semânticos de uma vez e nenhuma cascata

```
./quipo < $D/varios.qpo; echo "código: $?"
./quipo < $D/cascata.qpo; echo "código: $?"
```

```
Erro semântico na linha 2: índice 4 fora da faixa 1 até 3 da fileira 'v'
Erro semântico na linha 3: a condição de 'quando' precisa ser lógica, mas é inteiro
código: 1
Erro semântico na linha 1: '+' exige números, mas recebeu texto e inteiro
código: 1
```
No `cascata.qpo`, as linhas 2 e 3 usam `a`, mas só há um erro: a subexpressão errada recebe o tipo
interno `erro` e a variável `a` continua declarada como inteiro.

### D11. Erros de execução

```
./quipo -o $D/raiz < exemplos/avancado/ok/08_erro_execucao_exigencia.qpo > /dev/null
$D/raiz < exemplos/avancado/ok/08_erro_execucao_exigencia.in; echo "código: $?"
./quipo -o $D/faixa < exemplos/avancado/ok/09_erro_execucao_faixa.qpo > /dev/null
$D/faixa; echo "código: $?"
```

```
4
10
Erro de execução na linha 13: exigência de 'raiz_inteira' não atendida
código: 1
a = 70
Erro de execução na linha 5: valor 120 fora da faixa 0 até 100 do tipo 'Percentual'
código: 1
```

Há mais dois exemplos de erro de execução, se o professor pedir: `iniciante/ok/08_erro_execucao_divisao`
(entrada `100 0`: "divisão por zero", linha 4) e `intermediario/ok/08_erro_execucao_indice` (o
`conte` vai até 6 numa fileira 1 até 5: "índice 6 fora da faixa 1 até 5", linha 4).

### D12. Todos os testes

```
python3 testar.py
```

Última linha: `Total: 89 exemplos, 0 falha(s).` (se alguém acrescentar exemplos o total muda; o
que importa é `0 falha(s)`). Para um nível só: `python3 testar.py avancado`.

### D13. Se o professor pedir um programa na hora

Exemplo pronto: fileira de 10 elementos com os quadrados de 1 a 10.

```
cat $D/quadrados.qpo
./quipo -o $D/quadrados < $D/quadrados.qpo > /dev/null; echo "código: $?"
$D/quadrados
```

```
código: 0
1 4 9 16 25 36 49 64 81 100
Soma: 385  Média: 38.50
```

Para escrever outro programa ao vivo: `cat > $D/novo.qpo <<'FIM'`, colar o programa, uma linha só
com `FIM`, e então `./quipo -o $D/novo < $D/novo.qpo > /dev/null && $D/novo`.

---

## 4. Perguntas prováveis do professor

Os números de linha foram conferidos com `grep -n` em 01/12. Se o código mudar, procure pelo nome:
`grep -n "def nome" *.py`. Os caminhos são relativos a `projeto_final/compilador/`.

### 4.1 Visão geral

**1. Onde começa o compilador e onde as fases são chamadas?**
Em `quipo.py:main` (linha 113), que lê o fonte e chama `compilar_com_pilha_grande` → `compilar`
(linha 40). `compilar` chama, em ordem, `fase1_lexica.analisar`, `fase2_sintatica.analisar`,
`AnalisadorSemantico().analisar` e `GeradorLLVM().gerar`.

**2. Por que a compilação roda numa thread?**
A análise e a geração são recursivas sobre a árvore; um programa muito aninhado estoura a pilha
padrão do Python. `quipo.py:compilar_com_pilha_grande` (linha 68) aumenta o limite de recursão e
cria uma thread com 512 MB de pilha.

**3. Que árvore vocês usam? É uma AST?**
É a árvore sintática do ANTLR (cada nó é um `XxxContext`, criado em `gerado/QuipoParser.py`). Não
construímos uma AST separada: a fase 3 **anota** os nós (`.tipo`, `.const`, `.simbolo`) e a fase 4
lê as anotações. Os níveis da escada de precedência sem operador são só repassados
(`fase3_semantica.py:_repassa`, linha 768; na fase 4, `valor`, linha 562), então na prática ela
funciona como uma AST decorada.

**4. Vocês usam o Visitor do ANTLR?**
O ANTLR gera `gerado/QuipoParserVisitor.py` (opção `-visitor` em `gerar_parser.sh`), mas o
despacho é feito pelo nome da regra, que é a mesma ideia: `sentenca` chama `s_<Regra>` e `expr`
chama `x_<Regra>` com `getattr` (`fase3_semantica.py:sentenca` linha 459 e `expr` linha 761;
`fase4_gerador_llvm.py:sentenca` linha 275 e `valor` linha 562). Assim, a regra `durante` é
verificada em `AnalisadorSemantico.s_Durante` e traduzida em `GeradorLLVM.s_Durante`.

**5. Onde está documentado "onde fica cada coisa"?**
`docs/mapa_do_codigo.md`: para cada construção, o token, a regra da gramática, o método de
verificação e o método de tradução.

### 4.2 Análise léxica

**6. Onde o token é reconhecido?**
As regras estão em `gramatica/QuipoLexer.g4`; o ANTLR gera `gerado/QuipoLexer.py` (classe
`QuipoLexer`). Em `fase1_lexica.py:analisar` (linha 35) criamos o lexer, removemos os ouvintes de
erro padrão e chamamos `fluxo.fill()`, que produz todos os tokens. Depois percorremos os tokens
procurando `ERRO`, `HABITO`, `TEXTO_ABERTO` e inteiro maior que 2147483647.

**7. Como `conte` vira palavra reservada e `contador` vira nome?**
Regra do lexema mais longo: `contador` casa inteiro com `ID`, que é mais longo que `conte`. No
empate de tamanho vence a regra escrita primeiro, e as palavras reservadas estão antes de `ID`
(`QuipoLexer.g4`, linhas 6–36 e 71).

**8. Onde está a mensagem "'==' não existe na Quipo"?**
O token `HABITO` (`QuipoLexer.g4` linha 39) reconhece `== != && || ; % ...`; a dica vem do
dicionário `DICAS` em `fase1_lexica.py` (linha 17), usado em `analisar`.

**9. Por que todos os erros léxicos são listados, e não só o primeiro?**
Os erros léxicos são independentes entre si: um símbolo inválido não muda o significado do resto.
`analisar` junta todos numa lista e só no fim lança `ErroCompilacao`. Depois de um texto sem
fechar, o resto da linha é ignorado (`linha_ignorada`, linha 42) para não gerar erros falsos.

**10. Como funcionam acentos e arquivos de Windows?**
`quipo.py:ler_fonte` (linha 50) aceita UTF-8, UTF-16 e Latin-1, troca `\r\n` por `\n` e normaliza
para Unicode NFC. Na IR os nomes com acento viram ASCII em `fase4_gerador_llvm.py:ascii_nome`
(linha 45).

### 4.3 Análise sintática

**11. Onde a árvore é montada?**
`fase2_sintatica.py:analisar` (linha 45) cria o `QuipoParser` e chama `parser.programa()`. Cada
regra da gramática é um método do parser gerado (`gerado/QuipoParser.py`, `def programa` na
linha 376) que devolve o nó `ProgramaContext` com os filhos.

**12. Como é a precedência na gramática?**
Pela escada de regras em `QuipoParser.g4`, linhas 43–54:
`expr → ou → e → nao → igualdade → relacional → aditiva → mult → unaria → potencia → posfixa → primaria`.
Quanto mais funda a regra, maior a precedência (esquema expressão/termo/fator do livro). Por
exemplo, em `a + b * c` o `*` fica num nó `mult` abaixo do `aditiva`, então é feito antes.

**13. E a associatividade?**
`+ - * /` usam repetição `( op x )*` e são calculados da esquerda para a direita
(`_aritmetica` na fase 3, linha 846, e na fase 4, linha 642). `^` é `posfixa ( POT unaria )?`:
o lado direito chama `unaria`, que pode conter outra potência, então associa à direita
(`2 ^ 3 ^ 2 = 512`). `igualdade` e `relacional` usam `?`: `a < b < c` é erro sintático com dica.
O `-` unário fica acima da potência, então `-2 ^ 2 = -4`.

**14. Onde os erros sintáticos são tratados?**
`fase2_sintatica.py`: em `analisar` (linhas 48–49) trocamos o ouvinte padrão do ANTLR pela classe
`_Ouvinte` (linha 53). Seu método `syntaxError` (linha 56) recebe o primeiro erro e monta a
mensagem com `_explicar` (linha 80), que reconhece erros típicos (`x = 5`, `f(x)`, `v[1]`,
`if`, `e` em vez de `.e.`), ou com `_fim_inesperado` (linha 64), que aponta o `<<` sem `>>`.

**15. Por que a análise sintática para no primeiro erro?**
Depois de um erro sintático o parser precisaria adivinhar como continuar (modo pânico, Aho 4.1.4),
e isso gera mensagens falsas em sequência. Preferimos uma mensagem certa com a correção. O
`syntaxError` lança `ErroCompilacao`, que interrompe tudo.

**16. A gramática tem o problema do "else pendente"?**
Não. Todo bloco é obrigatoriamente delimitado por `<<` e `>>`, então cada `contrario` pertence sem
ambiguidade ao `quando` cujo bloco acabou de fechar (`condicional`, `QuipoParser.g4` linha 34).

### 4.4 Análise semântica

**17. Onde está a tabela de símbolos?**
Em `tabela_simbolos.py`: `Simbolo` (linha 11: nome, categoria, tipo, linha, valor, `por_referencia`,
`nome_ir`) e `Escopo` (linha 27: um dicionário mais o ponteiro `anterior`). É a tabela encadeada da
seção 2.7 do livro. A busca é `fase3_semantica.py:buscar` (linha 113), que sobe do escopo atual até
o global; a inserção é `declarar` (linha 127); `entrar` e `sair` (linhas 160 e 163) empilham e
desempilham escopos. Há escopo global, um por receita, um por bloco `<< >>` e um por `conte`.

**18. Onde é verificado o tipo da atribuição?**
`fase3_semantica.py:s_Atribuicao` (linha 468) acha o símbolo, rejeita constante e variável do
`conte`, aplica `@` e `:` (`seletores`, linha 568) e chama `armazenar` (linha 377), que usa
`tipos.atribuivel` (`tipos.py`, linha 126). A única conversão implícita é inteiro → real (S10).

**19. Onde estão os tipos da linguagem?**
`tipos.py`: `Basico` (classe na linha 26; `INTEIRO`, `REAL`, `TEXTO`, `LOGICO` nas linhas 36–39), `Faixa` (linha 54),
`Fileira` (linha 65), `Ficha` (linha 86), `Receita` (linha 100) e os internos `VAZIO` e `ERRO`
(linhas 50–51). No LLVM, `fase4_gerador_llvm.py:ty` (linha 32) traduz: `i32`, `double`, `i1`, `ptr`,
`[N x T]` e `%ficha.Nome.k`.

**20. Como o compilador evita a cascata de erros?**
Uma subexpressão errada recebe o tipo `ERRO` (`tipos.py` linha 51); todas as regras ignoram
operandos `ERRO` sem gerar nova mensagem. Uma declaração com erro registra o símbolo assim mesmo
(comentário "evita cascata" em `fase3_semantica.py`, linhas 132, 434 e 536). Demonstração:
`./demo.sh 10` (`cascata.qpo`).

**21. Por que duas passadas na análise semântica?**
Para permitir chamar uma receita antes da linha em que ela é declarada, inclusive recursão mútua
(`exemplos/avancado/ok/05_recursao.qpo`, com `eh_par` e `eh_impar`). A 1ª passada registra tipos
com faixa, fichas, constantes globais e as assinaturas das receitas (`assinatura`, linha 392); a
2ª verifica sentenças e corpos (`corpo_receita`, linha 420). Está em `analisar`, linha 60.

**22. Uma variável global pode ser usada antes de declarada?**
Não (S1). O símbolo guarda `ordem` (posição no arquivo), e `buscar` devolve `None` se a global é
de um item posterior ao atual. A mensagem diz a linha da declaração (`nao_declarado`, linha 166).

**23. Onde é verificado o `conte`?**
`fase3_semantica.py:s_Conte` (linha 523): limites inteiros, passo diferente de zero, novo escopo
com a variável do laço (categoria `conte`, que não pode receber valor) e contador de laços para o
`basta` (`s_Interrupcao`, linha 543).

**24. Onde são verificadas as chamadas de receita?**
`fase3_semantica.py:chamada` (linha 633) e `argumentos_receita` (linha 666): a receita existe,
número de argumentos, tipo de cada um, e fileira/ficha precisa ser variável, posição ou campo,
porque vai por referência. Procedimento (sem `dá`) dentro de expressão é erro (S26). As nativas
ficam em `nativa` (linha 694) e a lista em `NATIVAS` (linha 25).

**25. Onde se verifica `devolva` e a receita sem `devolva`?**
`s_Retorno` (linha 548) confere o valor contra o tipo de retorno; `corpo_receita` (linha 420)
acusa receita com `dá` sem nenhum `devolva` (S24).

**26. O que são as expressões constantes?**
Na fase 3, cada nó de expressão recebe `.const` quando o valor pode ser calculado na compilação
(literais, constantes `fixo em` e operadores); o cálculo é `_calcula` (linha 974). Isso permite
verificar na compilação índice e faixa constantes (S12, S13). A fase 4 usa o valor pronto
(`valor`, linha 562): `2 ^ 3 ^ 2` vira `512` na IR.

**27. Divisão por zero é erro de compilação?**
Não, é erro de execução (S18), mesmo com divisor constante, porque um ramo que nunca executa não
deve impedir a compilação. Na fase 3, `_aritmetica` não calcula a constante quando o divisor é
zero; na fase 4, `_aritmetica` (linha 642) chama `@__qp_divisor_i32` ou `@__qp_divisor_f64`
antes de `sdiv`/`srem`/`fdiv` (`ambiente_execucao.py`, linhas 216 e 221).

**28. Equivalência de tipos: por nome ou estrutural?**
Fileira é estrutural: mesma faixa e mesmo elemento (`tipos.Fileira.__eq__`). Ficha é por nome:
duas fichas são iguais só se forem a mesma declaração (`Tipo.__eq__` compara identidade). Livro,
seção 6.3.2.

### 4.5 Geração de código (LLVM IR)

**29. Onde fica o `main`?**
`fase4_gerador_llvm.py:principal` (linha 180) gera `define i32 @main()`: primeiro dá o valor
inicial a todas as globais, depois traduz as sentenças do nível do arquivo e termina com
`ret i32 0`. Cada receita vira `define T @r.nome.N(...)` em `receita` (linha 193). O módulo inteiro
é montado em `gerar` (linha 134).

**30. Como o `conte` vira IR?**
`fase4_gerador_llvm.py:s_Conte` (linha 339): duas `alloca i32` (a variável e o limite), avaliados
uma vez; blocos `conte.cond` (primeiro teste com `icmp sle`, ou `sge` se o passo é negativo),
`conte.corpo`, `conte.prox` (soma o passo em `i64` com `sext`, compara e faz `trunc`, para não
dar a volta no inteiro) e `conte.fim`. O `basta` é `br label` para o `fim` do laço mais interno
(`s_Interrupcao`, linha 376, usando a pilha `self.lacos`). Ver a IR do `./demo.sh 4`.

**31. Onde é feito o curto-circuito?**
`fase4_gerador_llvm.py:_logica` (linha 577), usado por `x_Ou` e `x_E`. O resultado fica numa
`alloca i1`; depois de cada operando há um `br i1` que salta direto para `logico.fim` quando o
resultado já está decidido (falso no `.e.`, verdadeiro no `.ou.`). Livro, seção 6.6.2. `./demo.sh 5`.

**32. Como funciona a passagem por referência?**
Na fase 3, `corpo_receita` marca `por_referencia = True` nos parâmetros fileira ou ficha
(`tabela_simbolos.Simbolo`, campo da linha 22), e `argumentos_receita` exige que o argumento seja
variável, posição ou campo. Na fase 4, `receita` (linha 193) declara esse parâmetro como `ptr` e
usa o próprio argumento como endereço; `chamada` (linha 471) passa o endereço calculado por
`endereco_lvalue` (linha 444). Tipos básicos vão por valor: o argumento é copiado para uma
`alloca` no início da função.

**33. Como se acessa `v@i`?**
`fase4_gerador_llvm.py:endereco` (linha 415). Índice constante: o deslocamento `i − A` é calculado
na compilação. Índice variável: `@__qp_indice` (`ambiente_execucao.py`, linha 186) confere
`A ≤ i ≤ B` e devolve `i − A`; depois vem `getelementptr [N x T], ptr v, i32 0, i32 desloc`
(base + deslocamento × largura, seção 6.4.3). O campo `p:c` é um `getelementptr` com a posição do
campo na ficha.

**34. Onde está a conversão inteiro → real?**
`fase4_gerador_llvm.py:converter` (linha 389) emite `sitofp i32 ... to double` (ou converte a
constante na hora); `convertido` (linha 398) converte e, se o destino é tipo com faixa, chama
`verificar_faixa` (linha 406) → `@__qp_faixa_i32` / `@__qp_faixa_f64`.

**35. Como o `mostre` vira IR?**
Fase 3: `nativa` confere os argumentos e o `com N casas`. Fase 4: `nativa` (linha 495) avalia os
argumentos da esquerda para a direita e chama `@__qp_escreve_i32/f64/txt/log` e, no `mostre`,
`@__qp_nova_linha`. Essas rotinas são geradas por `ambiente_execucao.py:rotinas` (linha 43; as de escrita nas linhas 62–80) e usam o
`printf` da biblioteca C.

**36. Como a entrada é lida pelo programa gerado?**
`pegue_inteiro/real/texto` viram `@__qp_pegue_i32/f64/txt` (`ambiente_execucao.py`, linhas 103,
147 e 160), que usam `scanf`. Fim da entrada devolve 0, 0.0 ou ""; entrada inválida é erro de
execução. `acabou[]` usa `getchar`/`ungetc` (linha 171).

**37. Por que as rotinas de apoio não aparecem sempre na IR?**
`GeradorLLVM.usar` (linha 92) marca cada rotina pedida; `ambiente` (linha 167) chama
`ambiente_execucao.rotinas`, que só escreve as marcadas. As reduções (`soma_de` etc.) são geradas
por tipo de elemento em `ambiente_execucao.reducao` (linha 265).

**38. Como ficam os textos na IR?**
Como `ptr` para uma string C em UTF-8. Cada literal distinto vira uma constante global `@.txt.N`
(`GeradorLLVM.cadeia`, linha 86; formato em `ambiente_execucao.constante_texto`, linha 36).
Comparação de textos usa `strcmp` (`_comparar`, linha 618).

**39. E uma fileira local muito grande?**
`GeradorLLVM.alocar` (linha 119): até 65536 células vai para a pilha (`alloca`); acima disso vai
para o heap (`@__qp_reservar`, que chama `malloc`), e `terminar` (linha 103) coloca `free` antes de
cada `ret`.

**40. Como os nomes da IR ficam únicos?**
Um contador só: `numero`, `novo` (rótulos como `durante.cond.12`) e `temp` (`%t13`), linhas 74–85.

**41. Onde o `exige` é verificado na execução?**
`fase4_gerador_llvm.py:receita` (linha 193): a receita com `exige` recebe um parâmetro extra
`i32 %linha.chamada`; na entrada calcula a condição e faz `br` para o corpo ou para
`@__qp_erro_exige` (`ambiente_execucao.py`, linha 254), que mostra a linha da chamada.

### 4.6 Linha de comando, executável e testes

**42. Onde os erros vão para a saída padrão?**
Erros de compilação: `quipo.py:main` faz `print(m)` de cada mensagem (linhas 124–125), apaga um executável antigo de mesmo nome (`apagar_saidas_antigas`) e devolve 1.
Os ouvintes padrão do ANTLR, que escrevem em stderr, foram removidos (`fase1_lexica.py` linha 38;
`fase2_sintatica.py` linhas 48–49). Erros de execução: `ambiente_execucao.py:falha` (linha 53)
chama `printf` (stdout) e `exit(1)`.

**43. Onde o clang é chamado? Como se gera o executável?**
`quipo.py:gerar_executavel` (linha 89): procura o `clang` com `shutil.which` e executa
`clang -O0 -Wno-override-module nome.ll -o nome -lm` (no macOS também
`-Wl,-stack_size,0x10000000`, pilha de 256 MB). Antes, `main` grava a IR em `nome.ll`; se o
clang der certo, imprime a IR na saída padrão (linha 143) e devolve 0; se falhar, devolve 2.

**44. Como é o formato das mensagens e os códigos de saída?**
`Erro léxico|sintático|semântico na linha N: mensagem`, código 1; `Erro interno ...`, código 2;
sucesso, código 0. O prefixo léxico é posto em `fase1_lexica.analisar`, o sintático em
`_Ouvinte.syntaxError` e o semântico em `quipo.compilar`.

**45. Precisa instalar o ANTLR?**
Não. O runtime Python do ANTLR 4.13.2 está na pasta `antlr4/` e os analisadores gerados em
`gerado/`. O Java só é necessário para regerar o parser depois de mudar um `.g4`, com
`./gerar_parser.sh` (usa `ferramentas/antlr-4.13.2-complete.jar`).

**46. Como o `testar.py` funciona?**
`testar.py:testar` (linha 37) compila cada `.qpo` pela entrada padrão. Em `ok/`, exige código 0 e
a IR impressa na saída padrão, executa com o `.in`, compara a saída com o `.esperado` e confere o
código de saída do programa (0, ou 1 nos exemplos de erro de execução, como `avancado/ok/08`).
Em `erro/`, exige código 1 e as mesmas mensagens. Exemplo sem `.esperado`, tempo esgotado e filtro
que não acha nenhum exemplo contam como falha. São 89 exemplos (26 corretos e 63 com erro).

### 4.7 Perguntas conceituais (livro do Aho)

**47. Qual a diferença entre análise léxica e sintática? Por que separar?**
A léxica agrupa caracteres em tokens usando expressões regulares (reconhecidas por autômatos
finitos); a sintática verifica a estrutura dos tokens com uma gramática livre de contexto
(autômato de pilha). Separar simplifica as duas gramáticas, deixa o léxico eficiente e isola
detalhes do texto (espaços, comentários, acentos). Aho, seção 3.1.

**48. O ANTLR gera que tipo de analisador?**
Descendente (top-down), por descida recursiva: cada regra vira um método. O ANTLR 4 usa ALL(*), um
LL adaptativo que olha quantos tokens precisar à frente para escolher a alternativa. A gramática
não tem recursão à esquerda (usamos repetição `*` na escada de precedência), como se espera de
gramáticas LL. Aho, seção 4.4.

**49. Qual a diferença para um analisador LR?**
O LR (yacc/bison) é ascendente: empilha tokens e reduz pelo lado direito das produções; aceita
recursão à esquerda e uma classe maior de gramáticas. O LL decide a produção olhando à frente,
de cima para baixo. Usamos o ANTLR, ferramenta da disciplina. Aho, seções 4.4 a 4.7.

**50. O que é tradução dirigida pela sintaxe no projeto de vocês?**
Atributos associados aos nós da árvore e regras para calculá-los. Na fase 3, `.tipo` e `.const`
são **sintetizados** (vêm dos filhos para o pai); o escopo atual, a receita atual e o tipo sobre
o qual age um seletor (`tipo_base`) fazem o papel de atributos **herdados**. A fase 4 é um esquema
de tradução: ao visitar cada nó, emite as instruções da tabela de `docs/traducao.md`. Aho,
capítulo 5 e seções 6.4 a 6.6.

**51. Código de três endereços e SSA: o que o LLVM usa?**
Código de três endereços tem no máximo um operador por instrução (`x = y op z`), com temporários.
O LLVM IR é um código de três endereços tipado em forma **SSA**: cada registrador `%t` recebe valor
uma única vez. Como as variáveis da Quipo mudam de valor, elas ficam na memória (`alloca`, `load`,
`store`) e não precisamos de `phi`; o `phi` só aparece nas rotinas de redução
(`ambiente_execucao.reducao`). Com otimização, o passo mem2reg do LLVM promoveria as `alloca` para
registradores SSA com `phi`; usamos `-O0`. Aho, seção 6.2 (6.2.4: SSA).

**52. O que é registro de ativação e onde aparece?**
É a área de memória de uma chamada: parâmetros, variáveis locais, endereço de retorno. Cada
chamada de receita cria um novo registro na pilha. No nosso código, cada `alloca` no bloco
`entrada` reserva um espaço nesse registro (`GeradorLLVM.alocar`, linha 119); o back-end do LLVM
monta o quadro de pilha. Por isso a recursão funciona: cada chamada tem as suas variáveis. Globais
ficam na área estática (`@g.nome = global`) e fileiras locais grandes no heap. Aho, seções 7.1 e 7.2.

**53. Vocês usaram backpatching para os desvios?**
Não foi preciso. O backpatching (Aho, seção 6.7) serve para preencher depois o destino de um desvio
gerado antes de o rótulo existir. Como geramos IR em texto, criamos os nomes dos rótulos antes
(`novo('conte.fim')`) e o LLVM aceita referência a rótulo que aparece mais adiante.

**54. Como tratam conversão de tipos?**
Só há coerção de alargamento, inteiro → real (S10, `tipos.atribuivel`), feita com `sitofp`
(`GeradorLLVM.converter`). Real para inteiro só explicitamente, com `inteiro_de`, que vira `fptosi`.
Aho, seção 6.5.2.

**55. Por que gerar código intermediário em vez de assembly?**
Separa a vanguarda (front-end, dependente da linguagem) da retaguarda (back-end, dependente da
máquina). O LLVM faz a seleção de instruções e a alocação de registradores para a máquina real;
o mesmo `.ll` serve para ARM (este Mac) e x86. Aho, seção 1.2.

---

## 5. Plano B

**Se o clang falhar** (por exemplo, "clang não foi encontrado" depois de uma atualização do macOS):
- Os erros léxicos, sintáticos e semânticos (D6 a D10) **não dependem do clang**: continuam
  funcionando e mostram os itens a, c.II, d, e, f.
- A IR é gravada em `nome.ll` **antes** de chamar o clang. Mostre-a com `cat $D/media.ll`
  (conferido: sem clang, o compilador grava o `.ll` e escreve
  `Erro interno: o clang não foi encontrado (no macOS: xcode-select --install)`).
- O `demo.sh` apaga os executáveis no fim; os da seção 3, feitos à mão na preparação, continuam
  em `/tmp/quipo_demo` (`$D/vendas`, `$D/alunos`, ...). Se houver dúvida sobre o clang, rodar os
  blocos D1 a D4 e D11 da seção 3 **antes** da apresentação.
- Conferir antes: `xcrun --find clang` deve mostrar `/Library/Developer/CommandLineTools/usr/bin/clang`.
  Se não mostrar, reinstalar com `xcode-select --install` (leva alguns minutos; fazer em casa).

**Se o `python3` do Homebrew falhar**, usar o do sistema (conferido: Python 3.9.6 compila e roda):
```
/usr/bin/python3 quipo.py -o $D/quadrados < $D/quadrados.qpo > /dev/null && $D/quadrados
```

**Se o HD externo ("HD duda") não montar**: a preparação normal (seção 0) já apresenta a partir da
cópia em `~/Desktop/compilador_quipo`, que não depende do HD. Se nem a cópia existir, usar o ZIP da
entrega guardado no pendrive ou na nuvem: descompactar, entrar na pasta `compilador` e rodar
`./demo.sh 0` e `python3 testar.py`. Se o `demo.sh` perder a permissão de execução ao
descompactar, rodar `chmod +x demo.sh quipo` (ou usar `bash demo.sh 4`).

**Se o terminal inteiro falhar (ou não houver tempo)**:
- Abrir `apresentacao/demo_saidas.txt`: tem a saída real de cada passo do `demo.sh` (os mesmos
  comandos da seção 3) e, no fim, a IR completa do `media.qpo`.
- Mostrar no editor os pares `.qpo`/`.esperado` de cada nível (`exemplos/<nível>/ok/` e `erro/`):
  o `.esperado` de `erro/` é exatamente o que o compilador imprime.
- Seguir as explicações de código da seção 2, que só precisam do editor.

**Se a apresentação for em outro computador**: precisa de Python 3.8+ e clang (Linux:
`sudo apt install python3 clang`). Nada de `pip`. No Linux a rotina de entrada usa `@stdin` em vez
de `@__stdinp` (`ambiente_execucao.py`, constante `STDIN`), escolhida automaticamente.

---

## 6. Pontos que o professor pode notar (respostas prontas)

- **"Por que há dois `store` seguidos na global `soma`?"** Todas as globais recebem o valor inicial
  no começo do `@main` (`principal`), porque uma receita chamada antes da linha da declaração pode
  usá-la e precisa encontrar um valor definido (`exemplos/avancado/ok/06_globais_e_locais.qpo`
  chama `mostra_contador[]` antes de `contador é inteiro vale 0`). O segundo `store` é o `vale`,
  executado quando o programa chega àquela linha.
- **"O que é o `.0` em `%ficha.Resumo.0`?"** É o sufixo k descrito em `docs/traducao.md` (linhas 18
  e 42): a ordem da ficha no arquivo, começando em 0. É gerado em `fase4_gerador_llvm.py`, linha 140
  (`f'%ficha.{ascii_nome(f.nome)}.{len(self.fichas)}'`), para que dois nomes de tipo nunca colidam,
  por exemplo duas fichas que ficam com o mesmo nome depois que os acentos são tirados.
- **"Para que serve o `QuipoParserVisitor.py` se vocês não usam?"** É gerado pela opção `-visitor`
  do `gerar_parser.sh`. Usamos o mesmo padrão com despacho pelo nome do método (pergunta 4).
- **"A divisão por 10 no exemplo não tem verificação de zero."** Correto: divisor constante
  diferente de zero não precisa (`f.const` não é `None` nem 0 em `_aritmetica`); qualquer outro
  divisor é verificado na execução.
- **"Na atribuição `v@(pegue_inteiro[]) recebe pegue_inteiro[]`, qual é lido primeiro?"** O valor
  da direita é avaliado antes do endereço do alvo (`s_Atribuicao` em `fase4_gerador_llvm.py`); a
  regra "da esquerda para a direita" da especificação vale para argumentos e operandos de
  expressões. Está escrito em `docs/traducao.md`, na linha de `alvo recebe e`.
- **"E recursão infinita?"** A especificação não fixa profundidade máxima. Cada chamada ocupa um
  registro de ativação na pilha (`alloca`); quando a pilha acaba, o sistema operacional encerra o
  processo (Segmentation fault/Bus error), como em C. O executável usa pilha de 256 MB no macOS
  (`quipo.py:gerar_executavel`); uma recursão simples chega a pelo menos 3 milhões de níveis.
- **"E `-2147483648 quociente -1`?"** O estouro dá a volta: o resultado é -2147483648 e o resto
  é 0. Em LLVM, `sdiv` desse caso é indefinido (no x86_64 derruba o programa), por isso
  `_divisao_inteira` (`fase4_gerador_llvm.py`) trata o divisor -1 à parte.
- **"Uma constante com o valor do tipo errado quebra o compilador?"** Não: `PI é real fixo em
  "3.14"` dá um único erro semântico com a linha, e a constante passa a ter o tipo `erro`, sem
  erros em cascata nos usos (`exemplos/avancado/erro/22_semantico_constante_tipo_errado.qpo`).
