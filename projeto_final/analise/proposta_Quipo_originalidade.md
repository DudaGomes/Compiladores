# Proposta de linguagem: **Quipo**

## 1. Nome, extensão e filosofia

- **Nome:** Quipo. O nome vem do *quipu*, o sistema de cordas com nós que os incas usavam para registrar dados.
- **Extensão:** `.qpo`
- **Filosofia (3 linhas):**
  1. O código se lê como instruções em português. Toda sentença simples termina em ponto final `.` e todo bloco fica entre `<<` e `>>`.
  2. Cada coisa se escreve de um jeito só: declarar é `x é T`, atribuir é `x recebe v`, chamar é `f[...]`, posição é `v@i` e campo é `p:campo`.
  3. A linguagem foi feita para processar dados sem armadilhas. A leitura é tipada, existe repetição por contagem, `mostre[...]` aceita vários valores, `/` sempre devolve real e os índices começam em 1 e são verificados.

---

## 2. Decisões léxicas

### 2.1 Palavras-chave (lista completa)

As palavras com acento também aceitam a forma sem acento. Isso reduz erro de LLM.

| Grupo | Palavras |
|---|---|
| Tipos | `inteiro`, `real`, `texto`, `logico`/`lógico`, `fileira`, `ficha` |
| Declaração | `é`/`eh`, `sao`/`são`, `valendo`, `fixo`, `em`, `de` |
| Funções | `receita`, `usa`, `dá`/`da`, `devolva` |
| Atribuição | `recebe` |
| Controle | `quando`, `senao`/`senão`, `repita`, `vezes`, `enquanto`, `conte`, `ate`/`até`, `pulando` |
| Literais lógicos | `verdade`, `mentira` |
| Operadores em palavra | `e`, `ou`, `nao`/`não`, `quociente`, `resto` |

Total: 30 palavras canônicas. Os nomes das funções nativas (`mostre`, `exiba`, `pegue_inteiro`, ...) **não** são palavras reservadas. Eles ficam pré-declarados na tabela de símbolos global, como o `print` da T07.

### 2.2 Identificadores
- Regra: `[\p{L}_][\p{L}\p{Nd}_]*`. Letras acentuadas são aceitas (`média`, `opção`), porque uma LLM escrevendo em português vai usá-las.
- Diferencia maiúsculas de minúsculas.
- Não pode ser palavra-chave. Na prática, ficam proibidos como nome: `e`, `de`, `em`, `da`, `ou`, `vezes`.
- Convenção (não obrigatória): fichas em `PascalCase` (`Aluno`), constantes em MAIÚSCULAS (`TAXA`), o resto em `minusculas_com_sublinhado`.

### 2.3 Literais
| Tipo | Forma | Exemplos | Inválidos |
|---|---|---|---|
| inteiro | `[0-9]+` | `0`, `42`, `1000` | `1_000` |
| real | `[0-9]+ '.' [0-9]+` (dígitos obrigatórios dos dois lados) | `3.14`, `0.5`, `10.0` | `.5`, `5.` (`5.` vira inteiro `5` seguido do ponto final), `3,14` |
| texto | entre aspas duplas, numa linha só | `"Olá"`, `"Média:\t"`, `"diz \"oi\"\n"` | `'oi'` |
| logico | palavras | `verdade`, `mentira` | `true`, `sim` |

Escapes de texto: `\n` (nova linha), `\t` (tabulação), `\"` (aspas), `\\` (barra). Texto sem aspas de fechamento gera erro léxico próprio ("texto não fechado").

### 2.4 Comentários
- Só há comentário de linha: `~~` até o fim da linha.
```
~~ isto é um comentário
soma recebe soma + x.   ~~ comentário no fim da linha
```

### 2.5 Fim de sentença e blocos
- **Toda sentença simples termina com `.`** (declaração, atribuição, chamada, `devolva`).
- **Blocos ficam entre `<<` e `>>`.** As construções compostas (`quando`, `repita`, `conte`, `receita`, `ficha`) terminam no `>>` e **não** levam ponto.
- A quebra de linha é espaço em branco comum, então não existe o problema de NEWLINE que havia na T07. A indentação é livre, mas recomendada.
- O separador de listas é `,` (identificadores, argumentos, parâmetros).

---

## 3. Item I: tipos básicos e derivados

**Forma geral:** `nomes é TIPO [valendo EXPR | fixo em EXPR].`

O verbo pode ser `é` (um nome) ou `são` (vários nomes). Variável sem `valendo` começa zerada: `0`, `0.0`, `""` ou `mentira`.

### 3.1 Básicos
```
idade é inteiro.
altura é real valendo 1.75.
nome é texto valendo "Ana".
aprovado é logico valendo verdade.
a, b, c são inteiro.
x, y são real valendo 0.5.        ~~ os dois começam com 0.5
```

### 3.2 Vetor: `fileira de N T`
- `N` é um literal inteiro ou uma constante inteira (`fixo`).
- O índice vai de **1 a N** e se acessa com `@`: `v@1`, `v@i`, `v@(i + 1)`.
- Matriz é uma fileira de fileiras.
```
notas é fileira de 10 real.
TAM é inteiro fixo em 20.
valores é fileira de TAM inteiro.
tabuleiro é fileira de 3 fileira de 3 inteiro.   ~~ matriz 3x3

notas@1 recebe 9.5.
valores@(TAM) recebe 7.
tabuleiro@2@3 recebe 1.                           ~~ linha 2, coluna 3
```

### 3.3 Registro: `ficha`
Fichas só podem ser declaradas no nível global. Os campos seguem a mesma forma de uma declaração, e o acesso a campo usa `:`.
```
ficha Aluno <<
    nome é texto.
    nota é real.
    faltas é inteiro.
>>

ficha Turma <<
    codigo é texto.
    alunos é fileira de 3 Aluno.
>>

a é Aluno.
a:nome recebe "Bruno".
a:nota recebe 8.25.

t é Turma.
t:alunos@1:nota recebe 7.0.          ~~ campo de ficha dentro de fileira dentro de ficha
lista é fileira de 30 Aluno.
lista@5:faltas recebe 2.
```

---

## 4. Item II: operadores e precedência

### 4.1 Tabela completa (do mais forte ao mais fraco)

| Nível | Operador | Aridade | Significado | Associatividade | Tipos aceitos → resultado |
|---|---|---|---|---|---|
| 1 | `( )` | — | agrupamento | — | — |
| 1 | `f[...]` | — | chamada | — | — |
| 1 | `@` | binário (pós-fixo) | posição em fileira | esquerda | fileira @ inteiro → elemento |
| 1 | `:` | binário (pós-fixo) | campo de ficha | esquerda | ficha : campo → tipo do campo |
| 2 | `^` | binário | potência | **direita** | inteiro^inteiro → inteiro; com real → real |
| 3 | `-` | unário | troca de sinal | direita | inteiro → inteiro; real → real |
| 3 | `+` | unário | identidade | direita | inteiro → inteiro; real → real |
| 4 | `*` | binário | multiplicação | esquerda | numérico → inteiro se os dois forem inteiros, senão real |
| 4 | `/` | binário | divisão **sempre real** | esquerda | numérico → real |
| 4 | `quociente` | binário | divisão inteira | esquerda | inteiro, inteiro → inteiro |
| 4 | `resto` | binário | resto da divisão | esquerda | inteiro, inteiro → inteiro |
| 5 | `+` | binário | soma | esquerda | numérico → inteiro ou real |
| 5 | `-` | binário | subtração | esquerda | numérico → inteiro ou real |
| 6 | `<` `<=` `>` `>=` | binário | relacionais | não associativo* | numérico, numérico → logico |
| 7 | `=` | binário | igualdade | não associativo* | mesmo tipo (texto compara conteúdo) → logico |
| 7 | `<>` | binário | diferença | não associativo* | mesmo tipo → logico |
| 8 | `nao` | unário | negação lógica | direita | logico → logico |
| 9 | `e` | binário | conjunção (curto-circuito) | esquerda | logico → logico |
| 10 | `ou` | binário | disjunção (curto-circuito) | esquerda | logico → logico |

\* O ANTLR trata esses operadores como associativos à esquerda, mas `a < b < c` vira `(a<b) < c`, que compara logico com inteiro. O semântico rejeita isso com erro de tipo, então na prática eles são não associativos.

Regras de tipo dos operadores:
- `inteiro` vira `real` sozinho em contexto misto (alargamento implícito).
- `real` para `inteiro` só com `inteiro_de[...]`. Fora disso é erro semântico.
- `=` é **comparação**, nunca atribuição.

### 4.2 Exemplos
```
r é real valendo -2 ^ 2.            ~~ -(2^2) = -4.0
p é inteiro valendo 2 ^ 3 ^ 2.      ~~ 2^(3^2) = 512
m é real valendo 7 / 2.             ~~ 3.5  (divisão real)
q é inteiro valendo 7 quociente 2.  ~~ 3
s é inteiro valendo 7 resto 2.      ~~ 1
k é inteiro valendo -q + +s * 2.    ~~ unários - e +
ok é logico valendo nao a > b e (c <> 0 ou d = 1).
~~ lê-se: (nao (a > b)) e ((c <> 0) ou (d = 1))
iguais é logico valendo nome = "Ana".  ~~ compara o conteúdo do texto
```

---

## 5. Item III: funções nativas

Todas são chamadas com colchetes, como qualquer receita: `nome[args]`.

### 5.1 Entrada (leitura da entrada padrão)
| Função | Retorno | Comportamento |
|---|---|---|
| `pegue_inteiro[]` | inteiro | lê um inteiro (`scanf "%d"`); se a entrada acabar, devolve 0 |
| `pegue_real[]` | real | lê um real (`scanf "%lf"`); aceita `7` e `7.5` |
| `pegue_texto[]` | texto | lê a linha inteira, sem o `\n`, até 255 caracteres |
```
n é inteiro valendo pegue_inteiro[].
preco é real valendo pegue_real[].
cliente é texto valendo pegue_texto[].
notas@i recebe pegue_real[].
```

### 5.2 Saída
| Função | Comportamento |
|---|---|
| `mostre[v1, v2, ...]` | escreve os valores colados, sem separador, e **pula linha** no fim. `mostre[]` só pula linha. |
| `exiba[v1, v2, ...]` | igual, mas **não** pula linha |

Formato de cada tipo: inteiro → `%d`; real → `%.2f`; texto → como está; logico → `verdade`/`mentira`.
```
mostre["Olá, ", nome, "! Você tem ", idade, " anos."].
exiba["Digite um número: "].
mostre["Média = ", m, "  aprovado? ", m >= 7].
~~ saída: Média = 7.50  aprovado? verdade
```

### 5.3 Utilidades
| Função | Assinatura | Exemplo |
|---|---|---|
| `tamanho[v]` | fileira → inteiro (constante de compilação) | `tamanho[notas]` → 10 |
| `comprimento[t]` | texto → inteiro (`strlen`) | `comprimento["casa"]` → 4 |
| `raiz[x]` | real → real (`sqrt`) | `raiz[2.0]` → 1.41 |
| `absoluto[x]` | inteiro→inteiro / real→real | `absoluto[-3]` → 3 |
| `real_de[i]` | inteiro → real | `real_de(5)` não; `real_de[5]` → 5.0 |
| `inteiro_de[x]` | real → inteiro (trunca) | `inteiro_de[3.9]` → 3 |
| `arredonde[x]` | real → inteiro (arredonda) | `arredonde[3.5]` → 4 |
| `maior_de[a, b]` | numérico → numérico | `maior_de[3, 9]` → 9 |
| `menor_de[a, b]` | numérico → numérico | `menor_de[2.5, 1.0]` → 1.0 |

---

## 6. Item IV: sentenças

### 6.1 Atribuição: `ALVO recebe EXPR.`
```
x recebe 10.
media recebe soma / N.
notas@i recebe notas@i * 1.1.
a:nota recebe (p1 + p2) / 2.
t:alunos@2:nome recebe "Carla".
```

### 6.2 Condicional: `quando COND << ... >> [senao quando COND << ... >>]* [senao << ... >>]`
```
quando nota >= 7 <<
    mostre["Aprovado"].
>> senao quando nota >= 4 <<
    mostre["Recuperação"].
>> senao <<
    mostre["Reprovado"].
>>
```

### 6.3 Repetição (três formas, todas com `<< >>`)
1. **Número fixo de vezes:** `repita N vezes << ... >>`. `N` é avaliado uma vez.
```
repita 3 vezes <<
    mostre["oi"].
>>
```
2. **Enquanto:** `repita enquanto COND << ... >>`
```
i é inteiro valendo 1.
repita enquanto i <= 5 <<
    exiba[i, " "].
    i recebe i + 1.
>>
```
3. **Contagem:** `conte VAR de INICIO ate FIM [pulando PASSO] << ... >>`
   - `VAR` é declarada automaticamente como inteiro, vale só dentro do bloco e é **somente leitura**.
   - Os limites são avaliados uma vez.
   - `PASSO` é um literal inteiro com sinal, diferente de 0. O padrão é 1.
```
conte i de 1 ate 10 <<
    soma recebe soma + notas@i.
>>
conte k de 10 ate 0 pulando -2 <<
    exiba[k, " "].          ~~ 10 8 6 4 2 0
>>
```

### 6.4 Chamada de função
- Como sentença: `nome[args].`
- Como expressão: `nome[args]`
```
relatorio[].
mostre["Total: ", soma_fileira[valores]].
r recebe hipotenusa[3.0, 4.0].
```

---

## 7. Item V: funções, variáveis locais e globais, constantes

**Declaração:** `receita NOME [usa P1 é T1, P2 é T2, ...] [dá TIPO_RETORNO] << corpo >>`

Retorno: `devolva EXPR.` (receita com `dá`) ou `devolva.` (receita sem `dá`).

Escopo:
- **Global:** declarado no nível mais externo do arquivo, fora de qualquer `<< >>`. Vale do ponto da declaração até o fim do arquivo, inclusive dentro das receitas declaradas depois.
- **Local:** declarado dentro de um bloco `<< >>`. Vale só naquele bloco. Parâmetros são locais da receita. Um nome local pode esconder um global.
- **Constante:** `NOME é TIPO fixo em EXPR.` Pode ser global ou local. Atribuir a ela é erro semântico.

Regras de passagem e retorno:
- Tipos básicos passam por valor.
- `fileira` e `ficha` passam **por referência**. O tamanho da fileira no parâmetro precisa ser igual ao do argumento.
- O retorno é sempre de tipo básico.
- Receitas podem ser chamadas antes de serem declaradas (duas passadas, como na T07). Recursão é permitida.

O programa principal são as sentenças do nível global, executadas em ordem. Não existe `main` explícito.

```
~~ ===== globais =====
TAXA é real fixo em 0.10.            ~~ constante global
total_desconto é real valendo 0.     ~~ variável global

ficha Produto <<
    nome é texto.
    preco é real.
>>

receita aplica_desconto usa p é Produto dá real <<
    LIMITE é real fixo em 50.0.            ~~ constante local
    desconto é real valendo p:preco * TAXA. ~~ variável local
    quando desconto > LIMITE <<
        desconto recebe LIMITE.
    >>
    total_desconto recebe total_desconto + desconto.   ~~ altera a global
    devolva p:preco - desconto.
>>

receita relatorio <<                       ~~ sem parâmetros e sem retorno
    mostre["Desconto acumulado: ", total_desconto].
>>

receita fatorial usa n é inteiro dá inteiro <<   ~~ recursiva
    quando n <= 1 << devolva 1. >>
    devolva n * fatorial[n - 1].
>>

~~ ===== programa principal =====
item é Produto.
item:nome recebe "Monitor".
item:preco recebe 900.0.
mostre[item:nome, " sai por ", aplica_desconto[item]].
relatorio[].
mostre["5! = ", fatorial[5]].
```

---

## 8. Os 3 algoritmos da aplicação

### 8.1 Média de 10 números lidos da entrada
```
~~ media.qpo
N é inteiro fixo em 10.
soma é real valendo 0.
repita N vezes <<
    soma recebe soma + pegue_real[].
>>
mostre["Media: ", soma / N].
```
Entrada `1 2 3 4 5 6 7 8 9 10` → saída `Media: 5.50`

### 8.2 Maior dentre 20 números lidos
```
~~ maior.qpo
maior é real valendo pegue_real[].
repita 19 vezes <<
    x é real valendo pegue_real[].
    quando x > maior <<
        maior recebe x.
    >>
>>
mostre["Maior: ", maior].
```
Variante com fileira e receita, para mostrar os tipos derivados:
```
QTD é inteiro fixo em 20.
nums é fileira de QTD real.

receita maior_da_fileira usa v é fileira de 20 real dá real <<
    m é real valendo v@1.
    conte i de 2 ate tamanho[v] <<
        quando v@i > m << m recebe v@i. >>
    >>
    devolva m.
>>

conte i de 1 ate QTD <<
    nums@i recebe pegue_real[].
>>
mostre["Maior: ", maior_da_fileira[nums]].
```

### 8.3 Os 15 primeiros termos de Fibonacci
```
~~ fibonacci.qpo
a é inteiro valendo 0.
b é inteiro valendo 1.
conte i de 1 ate 15 <<
    mostre[a].
    prox é inteiro valendo a + b.
    a recebe b.
    b recebe prox.
>>
```
Saída: `0 1 1 2 3 5 8 13 21 34 55 89 144 233 377`, um termo por linha.

Variante com fileira, tudo numa linha:
```
fib é fileira de 15 inteiro.
fib@1 recebe 0.
fib@2 recebe 1.
conte i de 3 ate 15 <<
    fib@i recebe fib@(i - 1) + fib@(i - 2).
>>
conte i de 1 ate tamanho[fib] <<
    exiba[fib@i, " "].
>>
mostre[].
```

---

## 9. Esboço da gramática (ANTLR 4)

### 9.1 Léxico (`QuipoLexer.g4`)
Os tokens de tipo têm prefixo `T_` para não colidir com os literais.
```antlr
lexer grammar QuipoLexer;

// --- palavras-chave (sempre ANTES de ID) ---
FICHA     : 'ficha' ;
RECEITA   : 'receita' ;
USA       : 'usa' ;
DA        : 'dá' | 'da' ;
DEVOLVA   : 'devolva' ;
T_INTEIRO : 'inteiro' ;
T_REAL    : 'real' ;
T_TEXTO   : 'texto' ;
T_LOGICO  : 'logico' | 'lógico' ;
FILEIRA   : 'fileira' ;
EH        : 'é' | 'eh' ;
SAO       : 'são' | 'sao' ;
VALENDO   : 'valendo' ;
FIXO      : 'fixo' ;
EM        : 'em' ;
DE        : 'de' ;
RECEBE    : 'recebe' ;
QUANDO    : 'quando' ;
SENAO     : 'senão' | 'senao' ;
REPITA    : 'repita' ;
VEZES     : 'vezes' ;
ENQUANTO  : 'enquanto' ;
CONTE     : 'conte' ;
ATE       : 'até' | 'ate' ;
PULANDO   : 'pulando' ;
VERDADE   : 'verdade' ;
MENTIRA   : 'mentira' ;
E         : 'e' ;
OU        : 'ou' ;
NAO       : 'não' | 'nao' ;
QUOCIENTE : 'quociente' ;
RESTO     : 'resto' ;

// --- delimitadores ---
ABRE   : '<<' ;
FECHA  : '>>' ;
ACOL   : '[' ;
FCOL   : ']' ;
APAR   : '(' ;
FPAR   : ')' ;
VIRG   : ',' ;
PONTO  : '.' ;
ARROBA : '@' ;
DOISP  : ':' ;

// --- operadores (os mais longos primeiro, por clareza) ---
DIFERENTE : '<>' ;
MENORIG   : '<=' ;
MAIORIG   : '>=' ;
MENOR     : '<' ;
MAIOR     : '>' ;
IGUAL     : '=' ;
MAIS      : '+' ;
MENOS     : '-' ;
ESTRELA   : '*' ;
BARRA     : '/' ;
CIRCUNF   : '^' ;

// --- literais ---
REAL_LIT     : [0-9]+ '.' [0-9]+ ;
INT_LIT      : [0-9]+ ;
TEXTO_LIT    : '"' ( '\\' [nt"\\] | ~["\\\r\n] )* '"' ;
TEXTO_ABERTO : '"' ( '\\' [nt"\\] | ~["\\\r\n] )* ;      // vira erro léxico "texto não fechado"
ID           : [\p{L}_] [\p{L}\p{Nd}_]* ;

COMENTARIO : '~~' ~[\r\n]* -> skip ;
ESPACO     : [ \t\r\n]+   -> skip ;
ERRO_CHAR  : . ;                                       // vira erro léxico "símbolo inválido"
```
Desempates garantidos pelas regras do ANTLR:
- `<<` ganha de `<`, e `<>` ganha de `<`.
- `3.14.` vira `REAL_LIT(3.14)` e depois `PONTO`. `5.` vira `INT_LIT(5)` e depois `PONTO`.
- `é` sozinho vira `EH`, porque `EH` vem antes de `ID`. Já `época` vira `ID`, porque o lexema mais longo vence.

### 9.2 Sintático (`QuipoParser.g4`)
```antlr
parser grammar QuipoParser;
options { tokenVocab = QuipoLexer; }

programa    : item* EOF ;
item        : declFicha | declReceita | sentenca ;

declFicha   : FICHA ID ABRE campo+ FECHA ;
campo       : listaIds copula tipo PONTO ;

declReceita : RECEITA ID (USA param (VIRG param)*)? (DA tipo)? bloco ;
param       : ID copula tipo ;

bloco       : ABRE sentenca* FECHA ;

sentenca
    : declVar
    | atribuicao
    | chamada PONTO
    | condicional
    | repeticao
    | contagem
    | retorno
    ;

declVar     : listaIds copula tipo inicial? PONTO ;
inicial     : VALENDO expr          # inicialVariavel
            | FIXO EM expr          # inicialConstante
            ;
listaIds    : ID (VIRG ID)* ;
copula      : EH | SAO ;

tipo
    : T_INTEIRO                     # tipoInteiro
    | T_REAL                        # tipoReal
    | T_TEXTO                       # tipoTexto
    | T_LOGICO                      # tipoLogico
    | FILEIRA DE tamanho tipo       # tipoFileira
    | ID                            # tipoFicha
    ;
tamanho     : INT_LIT | ID ;        // ID tem de ser constante inteira (semântico)

atribuicao  : alvo RECEBE expr PONTO ;
alvo        : ID ( ARROBA indice | DOISP ID )* ;
indice      : INT_LIT | ID | APAR expr FPAR ;

condicional : QUANDO expr bloco (SENAO QUANDO expr bloco)* (SENAO bloco)? ;

repeticao   : REPITA expr VEZES bloco         # repitaVezes
            | REPITA ENQUANTO expr bloco      # repitaEnquanto
            ;

contagem    : CONTE ID DE expr ATE expr (PULANDO MENOS? INT_LIT)? bloco ;

retorno     : DEVOLVA expr? PONTO ;

chamada     : ID ACOL (expr (VIRG expr)*)? FCOL ;

// precedência: alternativa de cima = mais forte (convenção do ANTLR 4)
expr
    : primario                                         # exprPrimario
    | expr ARROBA indice                               # exprIndice
    | expr DOISP ID                                    # exprCampo
    | <assoc=right> expr CIRCUNF expr                  # exprPotencia
    | op=(MENOS | MAIS) expr                           # exprUnario
    | expr op=(ESTRELA | BARRA | QUOCIENTE | RESTO) expr # exprMult
    | expr op=(MAIS | MENOS) expr                      # exprSoma
    | expr op=(MENOR | MENORIG | MAIOR | MAIORIG) expr # exprRelacional
    | expr op=(IGUAL | DIFERENTE) expr                 # exprIgualdade
    | NAO expr                                         # exprNao
    | expr E expr                                      # exprE
    | expr OU expr                                     # exprOu
    ;

primario
    : INT_LIT | REAL_LIT | TEXTO_LIT | VERDADE | MENTIRA
    | chamada
    | ID
    | APAR expr FPAR
    ;
```

### 9.3 Regras semânticas essenciais (Visitor, duas passadas, tipo `erro` contra cascata)
1. A passada 1 registra as fichas e as assinaturas das receitas. A passada 2 verifica todo o resto.
2. Variável e constante precisam ser declaradas antes de usar, olhando o texto. Não pode redeclarar no mesmo escopo.
3. Tipos: alargamento `inteiro→real` é implícito; o contrário é erro. Condições de `quando` e `repita enquanto` precisam ser `logico`. O `N` de `repita N vezes` precisa ser inteiro.
4. `@` só em fileira, com índice inteiro. `:` só em ficha, com campo existente.
5. Proibido atribuir a constante ou à variável de `conte`.
6. Chamadas: número e tipo dos argumentos conferem. `mostre` e `exiba` aceitam qualquer quantidade de argumentos de tipo básico.
7. `devolva EXPR` só em receita com `dá`, com tipo compatível. Receita com `dá` sem nenhum `devolva` é erro. `devolva` fora de receita é erro.
8. `v[i]` com `v` sendo fileira dá erro com dica: "v não é receita; para acessar uma posição use v@i".

---

## 10. Auditoria de originalidade

| Item | Construções | Lembra alguma linguagem conhecida? |
|---|---|---|
| **I** Tipos | `x é inteiro.`, `fileira de 10 real`, `ficha Nome << >>`, `v@i`, `p:campo`, `valendo` | Nenhuma linguagem clássica. Declaração por cópula ("X é Y") só lembra de longe o Inform 7, linguagem de ficção interativa. Os nomes `inteiro` e `real` são os do próprio enunciado. Ninguém indexa com `@` (C/Java/Python usam `[]`, Pascal `[]`, MATLAB `()`). |
| **II** Operadores | `+ - * / ^`, `quociente`, `resto`, `= <>`, `e ou nao` | Os símbolos matemáticos são universais. `<>` existe em Pascal/SQL/BASIC. Operadores lógicos em palavra existem no Python (`and/or/not`) e no Portugol (`e/ou/nao`). `quociente`/`resto` em palavra e `/` sempre real com `=` só para comparação são próprios. **Pascal, Python e Portugol ficam só neste item.** |
| **III** Nativas | `mostre[...]`, `exiba[...]`, `pegue_inteiro[]`, `pegue_real[]`, `pegue_texto[]`, `tamanho`, `raiz`... | Nenhuma. Os nomes são próprios: não são `print`/`printf`/`writeln`/`leia`/`escreva`/`input`. O item contribui só com nomes, porque a forma de chamar pertence ao item IV. |
| **IV** Sentenças | `x recebe v.`, `quando ... << >> senao << >>`, `repita N vezes`, `repita enquanto`, `conte i de a ate b pulando p`, `f[args].` | `repita N vezes` lembra o Logo (`repeat N [...]`). A chamada com colchetes `f[x]` lembra o Mathematica/Wolfram. `recebe`, `quando`, `conte ... pulando` são próprios (o `when` do Kotlin é um *switch*, outra coisa). **Logo e Mathematica aparecem só aqui.** |
| **V** Funções | `receita f usa a é T, b é T dá T << ... devolva x. >>`, global/local por posição, `T fixo em v` | Nenhuma. Os parâmetros vêm depois de `usa`, sem parênteses nem colchetes, o tipo de retorno depois de `dá`, e o retorno é `devolva` (não `return`/`retorne`). A constante "fixo em" é própria. |

**Conferência de repetição entre itens:**
- Pascal/SQL/BASIC (`<>`): só no II.
- Python e Portugol (operadores em palavra): só no II. Os comandos de controle **não** copiam o Portugol: não há `faca`, `fimse`, `fimenquanto`, `para...passo` nem `retorne`. A semelhança é só o vocabulário português comum.
- Logo e Mathematica: só no IV.
- Inform 7 (fraco): só no I.
- Nenhuma linguagem aparece em dois itens.

**Escolhas globais** (não pertencem a um item específico):
- O ponto final como fim de sentença também existe em Prolog, Erlang e COBOL. Vale apresentar como decisão léxica global ("a linguagem é escrita como prosa").
- `<< >>` como bloco e `~~` como comentário não vêm de nenhuma linguagem.

---

## 11. Riscos de uma LLM errar e como a sintaxe ajuda

| Erro provável da LLM | Como a Quipo reduz ou explica o erro |
|---|---|
| Escrever `x = 5` por hábito | `=` só compara, então dá erro sintático. A mensagem inclui a dica "para atribuir use `x recebe 5.`". Como existe uma forma única com palavra (`recebe`), o padrão é fácil de imitar a partir dos exemplos. |
| Esquecer o `.` no fim da sentença | O tratador de erros do ANTLR é personalizado: quando o token esperado é `PONTO`, o erro sai na **linha do token anterior**, com "falta '.' no fim da sentença". |
| Usar `{ }`, `if`, `while`, `for`, `return`, `print` | Todos viram ID ou caractere inválido, com erro na linha certa. O prompt da aplicação traz uma tabela de equivalências (C→Quipo). Todas as estruturas compostas usam `<< >>`, então é uma regra só para decorar. |
| Indexar com `v[i]` | O semântico detecta (fileira não é receita) e sugere `v@i`. |
| Indexar a partir de 0 (`conte i de 0 ate 9`) | A verificação de limites em tempo de execução para o programa com "índice 0 fora de 1..10 (linha 4)". O erro aparece, em vez de corromper memória. |
| Média truncada (`soma / 10` com inteiros) | `/` **sempre** devolve real, então a média sai certa por construção. Divisão inteira exige a palavra explícita `quociente`. |
| Escrever o real com vírgula (`3,14`) | Dá erro sintático com "use ponto decimal: 3.14". |
| Esquecer ou trocar acentos (`e` × `é`, `ate` × `até`, `senao`) | Todas as palavras com acento aceitam a versão sem acento (`eh`, `ate`, `senao`, `nao`, `sao`, `da`). |
| Concatenar texto com `+` | `mostre` e `exiba` aceitam vários argumentos, então concatenar não é necessário. O semântico rejeita `texto + texto` com dica para usar `mostre["a", b]`. |
| Ler a entrada com o tipo errado | Cada leitura diz o tipo no nome (`pegue_real[]`). Inteiro→real é implícito, e `pegue_real` também aceita `7`. |
| Variável sem valor inicial | Toda variável começa zerada, então não há comportamento indefinido. |
| Alterar o contador do laço (laço infinito) | A variável de `conte` é somente leitura (erro semântico). Os limites são avaliados uma vez só. |
| Esquecer `devolva` | Receita com `dá` sem `devolva` é erro semântico. O gerador ainda coloca um `ret` padrão por segurança. |
| Misturar declaração e atribuição | `é` declara e `recebe` atribui. As palavras são diferentes, então o erro "não declarada" ou "já declarada" sai claro. |

Formato das mensagens na saída padrão, uma por erro, com código de saída 1:
```
Erro lexico na linha 3: simbolo '$' nao reconhecido
Erro sintatico na linha 5: falta '.' no fim da sentenca
Erro semantico na linha 7: 'total' nao foi declarada
```

---

## 12. Mapeamento para LLVM IR

Cabeçalho comum de todo módulo gerado (ponteiros opacos `ptr`, compatíveis com o clang atual do macOS):
```llvm
declare i32 @printf(ptr, ...)
declare i32 @scanf(ptr, ...)
declare ptr @malloc(i64)
declare i32 @strcmp(ptr, ptr)
declare i64 @strlen(ptr)
declare double @llvm.sqrt.f64(double)
declare double @llvm.pow.f64(double, double)
declare void @exit(i32)
@.fmt_d   = private unnamed_addr constant [3 x i8] c"%d\00"
@.fmt_f   = private unnamed_addr constant [5 x i8] c"%.2f\00"
@.fmt_s   = private unnamed_addr constant [3 x i8] c"%s\00"
@.fmt_lf  = private unnamed_addr constant [4 x i8] c"%lf\00"
@.fmt_ld  = private unnamed_addr constant [3 x i8] c"%d\00"
@.fmt_lin = private unnamed_addr constant [11 x i8] c" %255[^\0A]\00"
@.nl      = private unnamed_addr constant [2 x i8] c"\0A\00"
@.verdade = private unnamed_addr constant [8 x i8] c"verdade\00"
@.mentira = private unnamed_addr constant [8 x i8] c"mentira\00"
@.vazio   = private unnamed_addr constant [1 x i8] c"\00"
```

| Quipo | LLVM | Observações |
|---|---|---|
| `inteiro` | `i32` | `add/sub/mul`, `sdiv` (`quociente`), `srem` (`resto`), `icmp slt...` |
| `real` | `double` | `fadd/fsub/fmul/fdiv`, `fcmp olt...`. O literal precisa estar em formato que o LLVM aceite, por exemplo `1.750000e+00` (usar `repr(float)` do Python ou a forma hexadecimal `0x...`). |
| `logico` | `i1` | `e`/`ou` com **curto-circuito**: blocos com `br` e `phi i1`. `nao` vira `xor i1 %x, true`. |
| `texto` | `ptr` (para `i8`, terminado em `\0`) | Literal é constante global `[n x i8]`, com **n em bytes UTF-8** contando o `\0` ("Média" tem 7 bytes). Escapes viram `\0A`, `\09`, `\22`, `\5C`. `=`/`<>` usam `strcmp`. Atribuir copia o ponteiro (textos são imutáveis). |
| `fileira de N T` | `[N x T]` | Local: `alloca [N x T]` **no bloco de entrada** da função. Global: `@g.v = global [N x T] zeroinitializer`. O acesso `v@i` calcula `%k = sub i32 %i, 1` e depois `getelementptr [N x T], ptr %v, i32 0, i32 %k`, depois de verificar os limites (abaixo). Matriz: `[3 x [3 x i32]]`. |
| `ficha Aluno` | `%Aluno = type { ptr, double, i32 }` | Campo: `getelementptr %Aluno, ptr %a, i32 0, i32 <índice do campo>`. Campos de texto começam apontando para `@.vazio`. |
| Parâmetro fileira/ficha | `ptr` | Por referência: a receita recebe o endereço. `tamanho[v]` é constante (vem do tipo). |
| Global com inicializador constante | `@g.x = global double 1.75` | |
| Global com inicializador em tempo de execução (`valendo pegue_real[]`) | `global double 0.0` e `store` em `@main`, no ponto em que aparece | O programa principal é o `@main` com as sentenças globais em ordem. |
| Constante (`fixo em`) | literal propagado; global vira `constant` | |
| `receita f usa ... dá T` | `define T @r.f(...)` | Nomes com prefixo e identificadores acentuados reescritos (`média` → `@r.m_C3A9dia`, ou contador `@r.f3`), porque nomes LLVM com acento só valem entre aspas. |
| `pegue_inteiro[]` / `pegue_real[]` | funções `internal` geradas no módulo, que chamam `scanf("%d" / "%lf")` sobre uma `alloca` iniciada em 0 | Se a entrada acabar, devolvem 0. |
| `pegue_texto[]` | `malloc(256)` + `scanf(" %255[^\n]")` | O espaço inicial do formato descarta o `\n` deixado por uma leitura numérica anterior. |
| `mostre[a, b]` / `exiba[...]` | uma chamada `printf` por argumento, com formato pelo tipo; `mostre` acrescenta `printf("\n")` | Logico: `select i1 %b, ptr @.verdade, ptr @.mentira` e depois `%s`. |
| `^` | inteiro: helper `internal` com laço; real: `@llvm.pow.f64` | |
| `raiz` / `absoluto` / conversões | `@llvm.sqrt.f64`; `select`; `sitofp`, `fptosi`, arredondamento com `@llvm.round.f64` + `fptosi` | |
| Verificação de índice | `icmp ult i32 %k, N` → `br` para `@__qp_erro_indice(i32 linha, i32 i, i32 N)`, que imprime e chama `exit(1)` | Erro de **execução**, separado dos erros de compilação. |

Exemplo, `mostre["Media: ", soma / N].`:
```llvm
%t1 = load double, ptr @g.soma
%t2 = fdiv double %t1, 1.000000e+01
call i32 (ptr, ...) @printf(ptr @.fmt_s, ptr @.str.0)
call i32 (ptr, ...) @printf(ptr @.fmt_f, double %t2)
call i32 (ptr, ...) @printf(ptr @.nl)
```

### Dificuldades previstas e decisões que evitam retrabalho
1. **`alloca` dentro de laço:** gerar todas as `alloca` no bloco de entrada da função, mesmo as de variáveis declaradas dentro de `repita` ou `conte`. Senão a pilha cresce a cada volta. A reinicialização (`valendo`) vira um `store` no ponto da declaração.
2. **Terminador no meio do bloco:** depois de `devolva` (um `ret`), abrir um rótulo novo inalcançável (`morto.N:`) para as instruções seguintes. Ao fim de toda receita, colocar um `ret` padrão (0 / 0.0 / false / `ret void`).
3. **Curto-circuito de `e`/`ou`:** exige `phi`. É preciso guardar em que bloco o valor da esquerda foi calculado, porque pode ter sido aninhado.
4. **`conte` com passo negativo:** o passo é literal, então o sentido (`sle` ou `sge`) é conhecido em tempo de compilação. O fim é avaliado uma vez e guardado numa variável oculta.
5. **Strings em UTF-8:** contar bytes, não caracteres, no tamanho `[n x i8]`. Ler o código com `sys.stdin.reconfigure(encoding="utf-8")` antes de `InputStream(sys.stdin.read())`.
6. **`printf` variádico no Apple Silicon:** declarar `@printf(ptr, ...)` e chamar com `call i32 (ptr, ...)`. O backend do clang aplica a ABI arm64 corretamente. Reais sempre como `double`.
7. **Ponteiros opacos:** emitir `ptr`, nunca `i8*` ou `i32*`. O clang 15+ (padrão no macOS atual) não aceita mais ponteiros tipados.
8. **Linha de comando, item 3.2c:**
   ```
   python3 quipo.py < programa.qpo
   ```
   - Com erro: imprime só a mensagem com a linha na saída padrão e sai com código 1.
   - Sem erro: grava `saida.ll`, roda `clang -x ir saida.ll -o programa -lm`, imprime a IR na saída padrão e sai com código 0.
   - Executar com `./programa < entrada.txt`.
9. **Escopo:** reaproveitar a tabela de símbolos encadeada da T07, com um nível novo para cada `<< >>`, para cada receita e para a variável de `conte`. Constantes ganham o flag `constante=True`.
