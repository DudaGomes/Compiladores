# Proposta de linguagem: **Mosaico** (mescla estratégica)

## 1. Nome, extensão e filosofia

- **Nome:** Mosaico. **Extensão:** `.mos`. **Compilador:** `mosaico` (Python + ANTLR 4, gera LLVM IR e executável via clang).
- **Filosofia:**
  1. Cada item da especificação (I a V) toma emprestado de **uma** linguagem pouco óbvia, e nenhuma se repete: Fortran, família ML, COBOL/Verilog, Eiffel/R e Ada/Julia. As palavras-chave são em português.
  2. Explícita e sem ambiguidade para LLMs. `=` só compara e `<-` só atribui. Toda declaração diz seu escopo. Todo bloco fecha com `fim`.
  3. Pequena o bastante para implementar até 01/dez, reaproveitando a T07: linhas como sentenças, Visitor em duas passadas, tabelas encadeadas e tipo `erro`.

---

## 2. Decisões léxicas

### 2.1 Palavras-chave (lista completa, todas reservadas e minúsculas)
O lexer aceita as palavras com acento e sem acento. Isso reduz os erros de LLM.

| Grupo | Palavras |
|---|---|
| Tipos | `inteiro` `real` `texto` `logico`/`lógico` `registro` `dimensao`/`dimensão` |
| Literais | `verdadeiro` `falso` |
| Operadores em palavra | `div` `mod` `e` `ou` `nao`/`não` |
| E/S | `exiba` `aceite` `sem` `avanco`/`avanço` |
| Controle | `se` `entao`/`então` `senaose` (também `senao se`/`senão se`) `senao`/`senão` `de` `ate`/`até` `repita` `percorra` `como` `passo` `fim` |
| Unidades e escopo | `programa` `funcao`/`função` `devolve` `eh`/`é` `global` `local` `constante` |

São 35 palavras distintas. `exiba` e `aceite` são comandos nativos. As funções utilitárias **não** são palavras-chave: usam o prefixo `$` (ver item III).

### 2.2 Identificadores
- Regex: `[\p{L}_][\p{L}\p{N}_]*`. Letras acentuadas são aceitas (`média`, `próximo`) e o compilador as converte para ASCII no IR.
- Diferenciam maiúsculas de minúsculas. Por convenção, constantes vão em MAIÚSCULAS.

### 2.3 Literais
| Tipo | Forma | Exemplos |
|---|---|---|
| inteiro | `[0-9]+` | `0` `42` `1000` |
| real | `[0-9]+ '.' [0-9]+ ([eE][+-]?[0-9]+)?` (exige dígito dos dois lados do ponto) | `3.14` `0.5` `2.0e3` |
| texto | entre aspas duplas, numa só linha, com os escapes `\n` `\t` `\"` `\\` | `"Média:\t"` `"diz \"oi\"\n"` |
| logico | `verdadeiro` `falso` | |

Não existe literal negativo. Um valor negativo se escreve com o operador unário `~` (ex.: `~5`, `~2.5`).

### 2.4 Comentários
- `--` até o fim da linha. Não há ambiguidade porque Mosaico não tem `-` unário.

### 2.5 Terminador de sentença
- A **quebra de linha** termina a sentença, como na T07: uma sentença por linha. Linhas em branco são livres. Não existe `;` terminador (o `;` só separa grupos de parâmetros, ver item V).

### 2.6 Delimitação de blocos
- Blocos de controle (`se`, `de…ate`, `percorra`) fecham com `fim` sozinho, ao estilo Eiffel.
- Unidades fecham com `fim <nome>` (`programa`, `funcao`), ao estilo Ada, e o nome tem de ser igual ao do cabeçalho.
- Registros fecham com `fim registro`, ao estilo Fortran.

### 2.7 Estrutura geral de um arquivo
```
-- (1) registros   (2) globais/constantes   (3) funções   (4) exatamente um programa
registro ... fim registro
constante inteiro :: N <- 10
global real :: total <- 0.0
funcao f(...) devolve inteiro eh ... fim f
programa principal eh ... fim principal
```
Registros e globais precisam ser declarados antes de serem usados. Funções podem ser chamadas antes da definição, porque a semântica roda em duas passadas.

### 2.8 Formato das mensagens de erro (saída padrão, código de saída 1, sem IR)
```
ERRO LEXICO linha 4: simbolo invalido '@'
ERRO SINTATICO linha 7: esperado 'fim' antes de 'senao'
ERRO SEMANTICO linha 9: variavel 'soma' nao declarada
```

---

## 3. Item I: tipos básicos e derivados (inspiração: **Fortran 90**)

A forma é `TIPO[, atributo] :: nome [<- valor], nome ...`. O `::` separa o tipo dos nomes, e a dimensão é um **atributo** do tipo, como no Fortran. No item V, a declaração ganha um prefixo de escopo (`local`, `global` ou `constante`).

```
-- tipos básicos
local inteiro :: idade <- 20
local real    :: altura <- 1.75, peso
local texto   :: nome <- "Ana"
local logico  :: aprovado <- falso

-- vetor (1 dimensão, índices de 1 a N; o tamanho é um literal inteiro ou uma constante)
local inteiro, dimensao(10) :: v
local real, dimensao(N)     :: notas
v[1] <- 7
notas[N] <- 9.5

-- registro (declarado no nível do arquivo)
registro Aluno
    texto :: nome
    inteiro :: matricula
    real, dimensao(3) :: notas
fim registro

-- variável de registro e vetor de registros: registro(Nome), como type(Nome) no Fortran
local registro(Aluno) :: a
local registro(Aluno), dimensao(30) :: turma
a%nome <- "Bia"            -- acesso a campo com '%' (Fortran)
a%notas[2] <- 8.0
turma[1]%matricula <- 2024
```

**Regras semânticas:**
- Um inteiro pode ir para um real (promoção implícita). Um real nunca vai para um inteiro sem `$inteiro`/`$arredonda`.
- Vetores não podem ser atribuídos inteiros de uma vez. Registros podem (cópia).
- Um campo pode ser básico, vetor ou outro registro já declarado.
- Erro: `local inteiro :: x <- 2.5` gera `ERRO SEMANTICO linha L: real nao pode ser atribuido a inteiro (use $inteiro ou $arredonda)`.

---

## 4. Item II: operadores (inspiração: **família ML**, SML/Haskell)

Marcas da família ML: `~` como menos unário (SML), `=` como igualdade (SML/OCaml), `<>` como diferença, `div`/`mod` em palavra, `^` como potência e `++` como concatenação (Haskell). Os lógicos são palavras em português, como `andalso`/`orelse`/`not` do SML.

| Nível (1 = mais forte) | Operador | Aridade | Associatividade | Tipos → resultado |
|---|---|---|---|---|
| 1 | `( )` `f(...)` `$nat(...)` `v[i]` `r%campo` | primário/pós-fixo | esquerda | |
| 2 | `^` potência | binário | **direita** | int^int→int; com real→real |
| 3 | `~` menos unário | unário prefixo | direita | int→int, real→real |
| 4 | `*` `/` `div` `mod` | binário | esquerda | `/` sempre dá real; `div` e `mod` só aceitam inteiros |
| 5 | `+` `-` `++` | binário | esquerda | `++` só aceita texto e dá texto |
| 6 | `=` `<>` `<` `<=` `>` `>=` | binário | **não associativo** | numéricos (com promoção) ou texto (strcmp) dão logico; `=` e `<>` também valem para logico |
| 7 | `nao` | unário prefixo | direita | logico→logico |
| 8 | `e` | binário | esquerda, curto-circuito | logico |
| 9 (mais fraco) | `ou` | binário | esquerda, curto-circuito | logico |

**Exemplos:**
```
local inteiro :: r <- ~2 ^ 2 + 10 div 3 * 2   -- ~(2^2) + ((10 div 3) * 2) = -4 + 6 = 2
local inteiro :: p <- 2 ^ 3 ^ 2               -- 2^(3^2) = 512
local real    :: m <- 7 / 2                   -- 3.5 (/ é sempre real)
local inteiro :: q <- 7 div 2                 -- 3
local inteiro :: s <- 7 mod 3                 -- 1
local texto   :: t <- "com" ++ "pila"         -- "compila"
local logico  :: ok <- nao r > 5 e p <> 0 ou falso   -- ((nao (r>5)) e (p<>0)) ou falso
```
- Comparações encadeadas como `1 < x < 10` são erro **sintático**. A mensagem sugere `1 < x e x < 10`.
- Condições de `se`/`ate` precisam ser `logico`. Um inteiro usado como condição é erro semântico.
- Divisão inteira por zero (`div` ou `mod`) gera erro de execução.

---

## 5. Item III: funções nativas (inspiração: **COBOL** para E/S e **Verilog** para utilitárias com `$`)

### 5.1 Saída: `exiba` (do `DISPLAY` do COBOL)
```
exiba "Olá, mundo"                    -- imprime e quebra a linha
exiba "Média: ", media, " pontos"     -- vários valores colados, sem espaço extra, e quebra
exiba "Digite um número: " sem avanco -- sem quebra de linha (WITH NO ADVANCING do COBOL)
exiba                                 -- só a linha em branco
```
Formatos: inteiro sai com `%d`; real com `%.2f`; texto com `%s`; logico como `verdadeiro`/`falso`. Vetor ou registro em `exiba` é erro semântico.

### 5.2 Entrada: `aceite` (do `ACCEPT` do COBOL) e funções `$le_*`
```
aceite x                   -- lê conforme o TIPO DECLARADO de x
aceite a, b, notas[i], al%nome
local real :: y <- $le_real()        -- forma de função, para usar em expressões
soma <- soma + $le_inteiro()
local texto :: palavra <- $le_texto()
```
Leitura por tipo: inteiro com `%d`; real com `%lf` (também aceita "7"); texto lê uma palavra com `%255s`. `aceite` em logico, vetor inteiro ou registro inteiro é erro semântico. Entrada inválida ou fim de arquivo imprime `erro de execucao: entrada invalida` e termina com código 1.

### 5.3 Utilitárias (prefixo `$`, como as system tasks de Verilog)
| Função | Assinatura | Descrição |
|---|---|---|
| `$tamanho(v)` | vetor → inteiro | número de elementos |
| `$comprimento(t)` | texto → inteiro | número de caracteres |
| `$raiz(x)` | num → real | raiz quadrada |
| `$abs(x)` | int→int, real→real | valor absoluto |
| `$real(i)` | inteiro → real | conversão |
| `$inteiro(r)` | real → inteiro | trunca |
| `$arredonda(r)` | real → inteiro | arredonda para o mais próximo |
| `$texto(x)` | int/real/logico → texto | converte para texto |
| `$max(a, b)` / `$min(a, b)` | num, num → num | maior / menor |
| `$le_inteiro()` `$le_real()` `$le_texto()` | → tipo | leitura como expressão |

```
exiba "raiz de 2 = ", $raiz(2)
exiba "tamanho = ", $tamanho(v), ", maior = ", $max(3, 9)
local texto :: msg <- "total: " ++ $texto(42)
```
Uma nativa desconhecida, como `$foo(1)`, gera `ERRO SEMANTICO linha L: funcao nativa '$foo' nao existe`.

---

## 6. Item IV: sentenças (inspiração: laços e condicional do **Eiffel**; atribuição `<-` do **R/APL**)

### 6.1 Atribuição: `alvo <- expressão`
```
x <- 10
v[i] <- v[i - 1] + 1
a%notas[3] <- (a%notas[1] + a%notas[2]) / 2
```
`<-` não gera ambiguidade porque `-` unário não existe: `x<-1` é sempre atribuição. `x = 1` sozinho na linha é erro sintático com a dica "use '<-' para atribuir".

### 6.2 Condicional: `se … entao … senaose … senao … fim`
```
se nota >= 7.0 entao
    exiba "aprovado"
senaose nota >= 4.0 entao
    exiba "recuperação"
senao
    exiba "reprovado"
fim
```

### 6.3 Repetição 1: laço `de … ate … repita`, condição de **parada** testada antes do corpo (o `from … until … loop` do Eiffel)
```
de i <- 1 ate i > 10 repita      -- a parte "de <atribuição>" é opcional
    exiba i
    i <- i + 1
fim

ate saldo <= 0 repita            -- equivale a "enquanto saldo > 0"
    saldo <- saldo - 100
fim
```

### 6.4 Repetição 2: laço contado `percorra a |..| b como i repita` (o `across a |..| b as i loop` do Eiffel)
```
percorra 1 |..| 10 como i repita          -- i = 1, 2, ..., 10 (inclusivo)
    exiba i
fim
percorra 10 |..| 1 passo ~2 como k repita -- 10, 8, 6, 4, 2
    exiba k
fim
```
- `i` é declarado **automaticamente** como inteiro, vale só no corpo e é **somente leitura**. Atribuir a ele é erro semântico.
- Os limites são avaliados uma vez. `passo` é opcional (padrão 1) e precisa ser um literal inteiro diferente de zero, podendo ter `~`.
- Se o início passa do fim, o corpo roda zero vezes.

### 6.5 Chamada de função
```
mostra_vetor(v)                  -- como sentença (o valor de retorno é descartado)
local real :: m <- media(notas)  -- como expressão
exiba fatorial(5)
```

---

## 7. Item V: funções, escopo e constantes (inspiração: **Ada** para unidades; **Julia** para qualificadores de escopo)

### 7.1 Declaração de função (o `function F (A, B : T; C : U) return T is … end F` do Ada)
```
funcao nome(TIPO :: p1, p2; TIPO :: p3) devolve TIPO eh
    ...corpo...
    devolve expressão
fim nome
```
- Os **grupos** de parâmetros são separados por `;`. Dentro de um grupo, os nomes do mesmo tipo vão separados por `,`.
- Sem `devolve TIPO` no cabeçalho, a função é um procedimento: não devolve valor e usa `devolve` sem expressão (opcional).
- Básicos (inteiro, real, texto, logico) passam por valor. Vetor e registro passam **por referência**.
- O parâmetro vetor tem tamanho fixo: `real, dimensao(5) :: v`. O tamanho do argumento precisa ser igual.
- O retorno pode ser básico ou `registro(R)`, nunca vetor. Recursão é permitida.

### 7.2 Escopo: todo declaração começa com um qualificador obrigatório
| Qualificador | Onde | Regras |
|---|---|---|
| `global` | só no nível do arquivo | visível em todas as funções e no programa; inicializador literal ou constante; sem inicializador vale zero, `""` ou `falso` |
| `local` | dentro de `funcao`/`programa`, em qualquer ponto do corpo | vale no bloco onde foi declarada e nos blocos internos; pode esconder uma global; inicializador pode ser qualquer expressão |
| `constante` | nos dois lugares | escalar, inicializador obrigatório e constante (literal, com `~` opcional, ou outra constante); atribuir a ela é erro semântico |

### 7.3 Programa principal (unidade principal no estilo Ada)
```
programa nome eh
    ...
fim nome
```

### 7.4 Exemplo com global, local e constante
```
constante inteiro :: N <- 5           -- constante global
global inteiro :: chamadas <- 0       -- variável global

funcao quadrado(inteiro :: x) devolve inteiro eh
    chamadas <- chamadas + 1          -- altera a global
    devolve x ^ 2
fim quadrado

funcao media(real, dimensao(5) :: v) devolve real eh
    local real :: soma <- 0.0         -- local
    constante real :: PESO <- 1.0     -- constante local
    percorra 1 |..| $tamanho(v) como i repita
        soma <- soma + v[i] * PESO
    fim
    devolve soma / $tamanho(v)
fim media

funcao mostra(texto :: rotulo; real :: valor) eh   -- procedimento
    exiba rotulo, ": ", valor
fim mostra

programa exemplo eh
    local real, dimensao(N) :: notas
    percorra 1 |..| N como i repita
        aceite notas[i]
    fim
    mostra("Média", media(notas))
    exiba "Quadrado de N: ", quadrado(N)
    exiba "Chamadas: ", chamadas
fim exemplo
```
Erros típicos de item V:
- `N <- 6` gera `ERRO SEMANTICO: 'N' e constante`.
- `global` dentro de função gera `ERRO SEMANTICO: 'global' so no nivel do arquivo`.
- `fim exempl` gera `ERRO SEMANTICO: 'fim exempl' nao corresponde a 'exemplo'`.

---

## 8. Os 3 algoritmos da aplicação

### 8.1 Média de 10 números lidos
```
-- media10.mos
programa media10 eh
    local real :: soma <- 0.0
    local real :: x
    percorra 1 |..| 10 como i repita
        aceite x
        soma <- soma + x
    fim
    exiba "Media: ", soma / 10
fim media10
```
Entrada `1 2 3 4 5 6 7 8 9 10`; saída `Media: 5.50`.

### 8.2 Maior dentre 20 números lidos
```
-- maior20.mos
programa maior20 eh
    local inteiro :: x, maior
    aceite maior
    percorra 2 |..| 20 como i repita
        aceite x
        se x > maior entao
            maior <- x
        fim
    fim
    exiba "Maior: ", maior
fim maior20
```
Para aceitar números reais, troque `inteiro` por `real`.

### 8.3 Os 15 primeiros termos de Fibonacci
```
-- fibonacci.mos
programa fibonacci eh
    local inteiro :: a <- 0
    local inteiro :: b <- 1
    local inteiro :: prox
    percorra 1 |..| 15 como i repita
        exiba a
        prox <- a + b
        a <- b
        b <- prox
    fim
fim fibonacci
```
Saída: de `0` a `377`, um termo por linha. Uma variante com `aceite n` e `percorra 1 |..| n` lê a quantidade da entrada.

---

## 9. Esboço da gramática (ANTLR 4; separar em `MosaicoLexer.g4` e `MosaicoParser.g4`)

```antlr
// ================= LÉXICO =================
lexer grammar MosaicoLexer;
INTEIRO:'inteiro'; REAL:'real'; TEXTO:'texto'; LOGICO:'logico'|'lógico';
REGISTRO:'registro'; DIMENSAO:'dimensao'|'dimensão';
VERDADEIRO:'verdadeiro'; FALSO:'falso';
DIV:'div'; MOD:'mod'; E:'e'; OU:'ou'; NAO:'nao'|'não';
EXIBA:'exiba'; ACEITE:'aceite'; SEM:'sem'; AVANCO:'avanco'|'avanço';
SE:'se'; ENTAO:'entao'|'então';
SENAOSE:('senao'|'senão') [ \t]* 'se';   // vem antes de SENAO; o lexema mais longo vence
SENAO:'senao'|'senão';
DE:'de'; ATE:'ate'|'até'; REPITA:'repita'; PERCORRA:'percorra'; COMO:'como'; PASSO:'passo';
FIM:'fim'; PROGRAMA:'programa'; FUNCAO:'funcao'|'função'; DEVOLVE:'devolve'; EH:'eh'|'é';
GLOBAL:'global'; LOCAL:'local'; CONSTANTE:'constante';

REAL_LIT : [0-9]+ '.' [0-9]+ ([eE] [+-]? [0-9]+)? ;
INT_LIT  : [0-9]+ ;
TEXTO_LIT: '"' ( '\\' [nt"\\] | ~["\\\r\n] )* '"' ;
NATIVA   : '$' [a-z_]+ ;
ID       : [\p{L}_] [\p{L}\p{N}_]* ;

SETA:'<-'; INTERVALO:'|..|'; DUPLO:'::'; CONCAT:'++';
DIF:'<>'; MENIG:'<='; MAIIG:'>='; MENOR:'<'; MAIOR:'>'; IGUAL:'=';
MAIS:'+'; MENOS:'-'; VEZES:'*'; BARRA:'/'; CIRC:'^'; TIL:'~'; PERC:'%';
ABREP:'('; FECHAP:')'; ABREC:'['; FECHAC:']'; VIRG:','; PVIRG:';';
COMENTARIO : '--' ~[\r\n]* -> skip ;
NL  : '\r'? '\n' ;
WS  : [ \t]+ -> skip ;
TEXTO_ABERTO : '"' ~["\r\n]* ;   // erro léxico: string sem fechamento
ERRO : . ;                       // erro léxico: símbolo inválido

// ================= SINTÁTICO =================
parser grammar MosaicoParser;
options { tokenVocab = MosaicoLexer; }

programa     : NL* (unidade (NL+ unidade)*)? NL* EOF ;
unidade      : declGlobal | declRegistro | declFuncao | declPrograma ;

declGlobal   : (GLOBAL | CONSTANTE) declCorpo ;
declLocal    : (LOCAL  | CONSTANTE) declCorpo ;
declCorpo    : tipo DUPLO itemDecl (VIRG itemDecl)* ;
itemDecl     : ID (SETA expr)? ;
tipo         : tipoBase (VIRG DIMENSAO ABREP tamanho FECHAP)? ;
tipoBase     : INTEIRO | REAL | TEXTO | LOGICO | REGISTRO ABREP ID FECHAP ;
tamanho      : INT_LIT | ID ;                         // ID precisa ser constante inteira

declRegistro : REGISTRO ID NL+ (campo NL+)+ FIM REGISTRO ;
campo        : tipo DUPLO ID (VIRG ID)* ;

declFuncao   : FUNCAO ID ABREP parametros? FECHAP (DEVOLVE tipoBase)? EH NL+ bloco FIM ID ;
parametros   : grupoParam (PVIRG grupoParam)* ;
grupoParam   : tipo DUPLO ID (VIRG ID)* ;
declPrograma : PROGRAMA ID EH NL+ bloco FIM ID ;

bloco        : (sentenca? NL)* ;

sentenca     : declLocal
             | atribuicao
             | condicional
             | lacoAte
             | lacoPercorra
             | saida
             | entrada
             | retorno
             | chamada ;
atribuicao   : alvo SETA expr ;
alvo         : ID (ABREC expr FECHAC | PERC ID)* ;
condicional  : SE expr ENTAO NL bloco (SENAOSE expr ENTAO NL bloco)* (SENAO NL bloco)? FIM ;
lacoAte      : (DE atribuicao)? ATE expr REPITA NL bloco FIM ;
lacoPercorra : PERCORRA expr INTERVALO expr (PASSO expr)? COMO ID REPITA NL bloco FIM ;
saida        : EXIBA (expr (VIRG expr)*)? (SEM AVANCO)? ;
entrada      : ACEITE alvo (VIRG alvo)* ;
retorno      : DEVOLVE expr? ;
chamada      : (ID | NATIVA) ABREP argumentos? FECHAP ;
argumentos   : expr (VIRG expr)* ;

// precedência em camadas (da mais fraca para a mais forte)
expr         : exprOu ;
exprOu       : exprE (OU exprE)* ;
exprE        : exprNao (E exprNao)* ;
exprNao      : NAO exprNao | exprRel ;
exprRel      : exprAdit (opRel exprAdit)? ;           // não associativo
opRel        : IGUAL | DIF | MENOR | MENIG | MAIOR | MAIIG ;
exprAdit     : exprMult ((MAIS | MENOS | CONCAT) exprMult)* ;
exprMult     : exprUn ((VEZES | BARRA | DIV | MOD) exprUn)* ;
exprUn       : TIL exprUn | exprPot ;
exprPot      : posfixo (CIRC exprUn)? ;               // ^ associa à direita, abaixo do ~
posfixo      : primario (ABREC expr FECHAC | PERC ID)* ;
primario     : INT_LIT | REAL_LIT | TEXTO_LIT | VERDADEIRO | FALSO
             | chamada | ID | ABREP expr FECHAP ;
```

**Checagens semânticas** (Visitor em duas passadas, como na T07; tipo `erro` para não gerar erros em cascata):
- **1ª passada:** registros, globais, constantes e assinaturas de funções.
- **2ª passada:** escopos encadeados (arquivo, função, bloco); compatibilidade de tipos e promoção int→real; condição `logico`; `=` e `<>` por tipo; `div`/`mod` só com inteiros; constante não atribuível; variável do `percorra` somente leitura; `passo` constante diferente de zero; tamanho de vetor literal ou constante; aridade e tipos de argumentos; vetor passado com tamanho igual; `devolve` com o tipo do cabeçalho e presente em função com retorno; `fim <nome>` igual ao cabeçalho; exatamente um `programa`; `global` só no nível do arquivo; nome de nativa válido.

---

## 10. Auditoria de originalidade

| Item | Lembra | Marcas emprestadas | Não usa |
|---|---|---|---|
| I (tipos) | **Fortran 90** | `TIPO :: nomes`, atributo `, dimensao(n)`, `registro(R)` como `type(R)`, `fim registro` como `end type`, campo `%`, índice começando em 1 | sem `int x;` (C), sem `x: int` (Pascal/Python) |
| II (operadores) | **SML/Haskell (família ML)** | `~` unário, `=` igualdade, `<>`, `div`/`mod`, `^` potência, `++` concatenação, lógicos em palavra | sem `== != && \|\| ! %` (C/Java), sem `**` (Fortran/Python) |
| III (nativas) | **COBOL** (E/S) e **Verilog** (`$`) | `exiba … sem avanco` como `DISPLAY … WITH NO ADVANCING`, `aceite` como `ACCEPT` com leitura guiada pelo tipo, `$raiz`/`$tamanho` como `$sqrt`/`$size` | sem `printf/scanf/print/input/leia/escreva` (C/Python/Portugol) |
| IV (sentenças) | **Eiffel** (controle) e **R/APL** (atribuição) | `de … ate … repita … fim` como `from … until … loop … end`, `percorra a \|..\| b como i` como `across a \|..\| b as i`, `se/entao/senaose/senao/fim`, `<-` | sem `while/for(;;)/{}` (C), sem `enquanto/para…fimpara` (Portugol), sem `:=` (Pascal) |
| V (funções) | **Ada** (unidades) e **Julia** (escopo) | `funcao … devolve T eh … fim nome` como `function … return T is … end Nome`, grupos de parâmetros com `;`, `programa X eh … fim X`, qualificadores `global`/`local`/`constante` como `global`/`local`/`const` | sem `def`/`int f(){}`/`function f(){}`, sem `begin`/`inicio` |

**Nenhuma linguagem aparece em dois itens.** Sobreposições parciais conhecidas, para a dupla avaliar:
- `div`, `mod` e `<>` (item II) também existem em **Pascal**. O `;` entre grupos de parâmetros (item V) também. A mitigação é que o grupo de Mosaico é `TIPO :: nomes` (de trás para frente em relação ao Pascal `nomes: tipo`) e que não existe `begin`/`inicio`/`var`. Para eliminar o risco, é possível trocar `<>` por `~=`. Recomendo manter `<>` e defender o item II como SML (o `~` unário e o `^` mostram isso).
- `se/entao/senaose/fim` (item IV) tem a mesma forma do Lua. A palavra `local` (item V) também existe em Lua, mas aqui é palavra portuguesa e vem acompanhada de `global` e `constante` (o trio do Julia).
- Nenhum item usa sintaxe de C, Java, Python ou Portugol/VisualG.

---

## 11. Riscos de uma LLM errar e como a sintaxe os reduz

| Risco | Efeito | Mitigação no desenho ou no compilador |
|---|---|---|
| Usar `=` para atribuir | erro sintático | `=` só existe como comparação; mensagem com a dica "use '<-' para atribuir" |
| Escrever `-x` (menos unário) | erro sintático | mensagem com a dica "negativo usa '~'"; `0 - x` também funciona |
| Esquecer `local` / `global` | erro sintático | regra única ("toda declaração começa com um qualificador") repetida em todos os exemplos; mensagem com dica |
| Acentos (`não`, `então`, `até`, `função`, `é`) | erro léxico | o lexer aceita as duas grafias |
| `senao se` em duas palavras | exigiria `fim` extra | `senao se` é lido como o token `senaose` |
| Indexar a partir de 0 | resultado errado | `percorra 1 \|..\| n` torna natural começar em 1; checagem de limites em execução com mensagem e linha |
| Indexar com `v(i)` (Fortran) | erro semântico | dica "vetores usam v[i]" |
| Esquecer o `$` em `raiz(x)` | erro semântico | dica "funcoes nativas usam '$'" |
| Juntar texto com número usando `+` | erro semântico | `exiba` aceita vários valores com `,`; dica `$texto` ou `,` |
| Usar `,` entre grupos de parâmetros | erro sintático | dica "grupos de parametros separados por ';'"; o mesmo tipo em vários nomes aceita `,` |
| Inverter a condição do `de…ate` (parada, não continuação) | laço errado | o laço contado `percorra` atende os 3 algoritmos; o prompt destaca "ate = condição de PARADA" |
| Ler com uma função `leia()` | erro semântico | `aceite x` lê pelo tipo, sem formato; `$le_real()` como alternativa |
| Variável do laço não declarada | não acontece | `percorra … como i` já declara `i` |
| Média com divisão inteira | resultado truncado | `/` sempre devolve real; `div` é explícito |
| `fim se` / `fimse` | erro sintático | regra única: blocos fecham com `fim`, unidades com `fim nome`; mensagem "esperado 'fim'" |

**Estratégia de prompt para a etapa 3.3:**
1. Especificação compacta (seções 2 a 7).
2. Uma "cola" com as 10 regras de ouro: `<-`, `~`, qualificador obrigatório, `fim`, `fim nome`, `[ ]` indexado a partir de 1, `$nativa`, `aceite`, `exiba a, b`, `;` entre grupos de parâmetros.
3. Dois programas completos de exemplo diferentes dos pedidos.
4. A ordem "responda só com o código Mosaico".

---

## 12. Mapeamento para LLVM IR (texto, compilado com clang no macOS arm64)

| Construção | LLVM |
|---|---|
| inteiro | `i32` |
| real | `double` |
| logico | `i1` em registradores, guardado como `i1` em `alloca` |
| texto | `ptr` (`i8*`); literais em `@.str.N = private constant [k x i8] c"...\00"`; `++` faz `strlen`×2, `malloc`, `memcpy`/`strcpy`+`strcat`; comparações com `strcmp` |
| vetor `T, dimensao(N)` | `alloca [N x T]` (local) ou `@g = global [N x T] zeroinitializer`; `v[i]` vira `sub i, 1` com checagem `icmp uge idx, N`, que desvia para `@__erro_indice(linha, i, N)`, e então `getelementptr [N x T], ptr %v, i32 0, i32 idx` |
| registro | `%Aluno = type { ptr, i32, [3 x double] }`; campo vira `getelementptr %Aluno, ptr %a, i32 0, i32 k`; atribuir registro inteiro faz `load`/`store` do struct (ou `memcpy`) |
| global / constante | `@g_nome = global i32 0`; constantes escalares são dobradas e emitidas como literal (não geram símbolo) |
| locais | todo `alloca` vai no bloco de entrada da função (inclusive os de blocos internos e a variável do `percorra`), assim o tamanho da pilha não cresce dentro de laços |
| parâmetros | básicos por valor; vetor e registro como `ptr` |
| `exiba` | `call i32 (ptr, ...) @printf(ptr @.fmt, ...)`, com o formato montado na compilação (`"%s%d%.2f\n"`); logico vira `select i1 %b, ptr @.verdadeiro, ptr @.falso`; `sem avanco` omite o `\n` |
| `aceite` | `call i32 (ptr, ...) @scanf(ptr @.fmt_d, ptr %x)` (`%d`, `%lf`, `%255s` em um buffer `malloc(256)`); se o retorno for diferente de 1, chama `@__erro_entrada()`, que faz `puts` e `exit(1)` |
| `e` / `ou` | curto-circuito com `br` e `phi i1` |
| `se/senaose/senao` | cadeia de blocos `cond`, `entao`, `proximo` e `fim` |
| `de … ate` | `init` → `cab: %c = cond; br %c, %fim, %corpo` → `corpo: …; br %cab` |
| `percorra a\|..\|b passo k` | avalia `a` e `b` uma vez; como `k` é constante, a comparação é fixa (`sle` se k>0, `sge` se k<0); incrementa com `add i32 %i, k` |
| `^` | real: `@llvm.pow.f64`; inteiro: função auxiliar `@__pot_i32` (laço em IR, expoente negativo dá erro de execução) |
| `/` | `sitofp` nos operandos inteiros e depois `fdiv`; `div`/`mod` viram `sdiv`/`srem` com teste de zero |
| nativas | `$raiz`→`@llvm.sqrt.f64`; `$abs`→`select`/`@llvm.fabs.f64`; `$real`→`sitofp`; `$inteiro`→`fptosi`; `$arredonda`→`@llvm.round.f64`+`fptosi`; `$texto`→`snprintf` em buffer com `malloc`; `$comprimento`→`strlen`; `$tamanho`→constante N; `$max`/`$min`→`icmp`/`fcmp`+`select` |
| executável | o compilador escreve `saida.ll`, roda `clang saida.ll -o programa` e imprime o IR na saída padrão. Uso: `python3 mosaico.py < prog.mos` e depois `./programa < entrada.txt` |

**Dificuldades previstas:**
1. **Ponteiros opacos.** Clang recente (LLVM 17 ou mais novo) usa `ptr`. Emita sempre `ptr` em vez de `i32*` e confira com `clang --version` antes de reaproveitar o gerador da T07.
2. **Chamadas variádicas.** `printf`/`scanf` precisam da assinatura `(ptr, ...)` na chamada. Real em `printf` precisa ser `double` (já é).
3. **Memória de texto.** Concatenações e `$texto` alocam memória que nunca é liberada. Isso é aceitável no projeto e deve ser documentado.
4. **Nomes no IR.** Identificadores acentuados são convertidos para ASCII (`média`→`m_dia_1`) ou recebem nomes numerados. Os nomes globais levam prefixo `g_`/`f_` para não colidir com `printf`, `main` etc. O `programa` vira `define i32 @main()`.
5. **Retorno de registro.** `ret %R %val` funciona por valor. Em registros grandes, prefira passar um ponteiro oculto (sret) ou simplesmente proibir retornar registro, se faltar tempo.
6. **Funções sem `devolve` em todos os caminhos.** Emita um `ret` padrão (zero) no fim para o IR continuar válido.
7. **Leitura de texto.** `%255s` lê uma palavra só. Ler linhas inteiras misturadas com `scanf` numérico dá problema, por isso fica fora do escopo.
8. **Linha dos erros.** Use `ctx.start.line` em todos os nós semânticos. Os erros léxicos e sintáticos vêm de um `ErrorListener` próprio do ANTLR que imprime `ERRO LEXICO/SINTATICO linha N: ...` e encerra com código 1.

**Corte de escopo, se o prazo apertar:** vetores de uma dimensão só; registros sem retorno por valor; `++` e `$texto` por último. Nenhum desses é necessário para os três algoritmos da aplicação.

Gramáticas da T07 consultadas como base: `/Volumes/HD duda/analisador/tarefa07/gramatica/LinguagemLexer.g4` e `/Volumes/HD duda/analisador/tarefa07/gramatica/LinguagemParser.g4`. A estrutura de `NEWLINE` por sentença, o desempate de palavras reservadas antes de `ID` e o padrão `tipo ID (COMMA ID)*` foram mantidos e adaptados.