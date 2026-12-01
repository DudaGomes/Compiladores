# Proposta de linguagem: **Caju**

## 1. Nome, extensão e filosofia

- **Nome:** Caju (o caju é o fruto-símbolo do Piauí). **Extensão:** `.caju`
- **Filosofia:**
  1. Cada sentença ocupa uma linha e começa por uma palavra reservada. A única exceção é a chamada de rotina, que começa pelo nome da rotina. Assim o parser, e a LLM, sabem pelo primeiro token que tipo de sentença está diante deles.
  2. Todo bloco abre com `[:` e fecha com `:]`. Vale para condicional, laço, rotina e registro, sem exceção, e a indentação nunca tem significado.
  3. Os tipos são sempre explícitos e só existe uma conversão implícita, de inteiro para real. Para cada coisa há uma única forma de escrever: `seja` declara, `mude ... para` atribui e `devolve` retorna.

---

## 2. Decisões léxicas

**Palavras reservadas (lista completa, 24, todas minúsculas e sem acento):**
```
seja fixe mude para vale
inteiro real texto logico nada
vetor de registro campo
quando senao enquanto repita vezes com
rotina devolve
verdadeiro falso
```
As funções nativas (`exibe`, `exibelinha`, `le_inteiro`...) **não** são palavras reservadas. Elas ficam pré-declaradas na tabela de símbolos global, como o `print` da T07, e redeclarar uma delas é erro semântico.

| Elemento | Regra | Exemplos |
|---|---|---|
| Identificador | `[a-zA-Z_][a-zA-Z_0-9]*`; distingue maiúsculas e minúsculas; não pode ser palavra reservada | `soma`, `maior_valor`, `Aluno`, `x2` |
| Literal inteiro | `[0-9]+` | `0`, `42`, `1000` |
| Literal real | `[0-9]+ '.' [0-9]+`, sempre com dígitos dos dois lados | `0.5`, `3.14`, `10.0` (`.5` e `5.` são erro léxico) |
| Literal texto | entre aspas duplas, numa única linha; escapes `\n`, `\t`, `\"`, `\\` | `"Media: "`, `"linha\n"`, `"ele disse \"oi\""` |
| Literal lógico | `verdadeiro` / `falso` | |
| Comentário | `#` até o fim da linha | `# isto é comentário` |
| Terminador de sentença | quebra de linha (`\n` ou `\r\n`); linhas em branco são permitidas | |
| Bloco | `[:` abre e `:]` fecha. O `[:` fica no fim da linha do cabeçalho e o `:]` sozinho na sua linha (ou seguido de `senao`) | ver abaixo |

Não existem `;`, `{`, `}`, `&` sozinho nem `|` sozinho. Qualquer caractere fora do alfabeto vira o token `ERRO` e gera erro léxico com o número da linha.

```
quando x > 0 [:
    exibelinha("positivo")
:] senao [:
    exibelinha("nao positivo")
:]
```

---

## 3. Item I: tipos básicos e derivados

**Forma única:** `seja <nome> <tipo> [vale <expressão>]`. Sem `vale`, a variável começa com o valor padrão: `0`, `0.0`, `""` ou `falso`.

| Tipo | Palavra | Exemplo |
|---|---|---|
| inteiro (32 bits) | `inteiro` | `seja idade inteiro vale 20` |
| real (double) | `real` | `seja altura real vale 1.75` |
| string | `texto` | `seja nome texto vale "Ana"` |
| booleano | `logico` | `seja ok logico vale verdadeiro` |
| vetor | `vetor N de T` | `seja notas vetor 5 de real` |
| matriz | `vetor N de vetor M de T` | `seja tab vetor 3 de vetor 4 de inteiro` |
| registro | `registro Nome [: campo c T ... :]` | ver abaixo |

```
# básicos
seja idade inteiro vale 20
seja altura real vale 1.75
seja nome texto vale "Ana"
seja aprovado logico vale verdadeiro
seja contador inteiro              # sem vale: começa em 0

# vetor: posições de 1 a N, todas iniciadas com o valor padrão
seja notas vetor 5 de real
mude notas[1] para 9.5
seja tab vetor 3 de vetor 4 de inteiro
mude tab[2][3] para 7

# registro: declarado no nível global; cada campo segue "campo <nome> <tipo>"
registro Aluno [:
    campo nome texto
    campo nota real
    campo faltas inteiro
:]
seja a Aluno
mude a.nome para "Bia"
mude a.nota para 8.0
seja turma vetor 30 de Aluno
mude turma[1].nota para 9.5
```

**Regras semânticas do item I:**
- O tamanho do vetor é um literal inteiro positivo ou uma constante `fixe` inteira definida com literal.
- **O índice começa em 1** e vai até N. Combina com `repita N vezes com i`, cujo contador vai de 1 a N.
- Vetor ou registro inteiro não pode ser atribuído com `mude`; atribui-se elemento a elemento ou campo a campo.

---

## 4. Item II: operadores e precedência

Da precedência mais forte para a mais fraca:

| Nível | Operadores | Tipo | Aridade | Associatividade |
|---|---|---|---|---|
| 1 | `( )` agrupamento, `f(...)` chamada, `v[i]` índice, `r.c` campo | — | pós-fixo | esquerda |
| 2 | `^` potência | aritmético | binário | **direita** (`2^3^2` = `2^9`) |
| 3 | `-` negação, `!` não lógico | aritmético / lógico | **unário** prefixo | direita |
| 4 | `*` `/` `%` | aritmético | binário | esquerda |
| 5 | `+` `-` | aritmético | binário | esquerda |
| 6 | `<` `<=` `>` `>=` | relacional | binário | não associativo |
| 7 | `==` `!=` | relacional | binário | não associativo |
| 8 | `&&` e lógico (curto-circuito) | lógico | binário | esquerda |
| 9 | `\|\|` ou lógico (curto-circuito) | lógico | binário | esquerda |

**Regras de tipo:**
- `+ - *` com dois inteiros dão inteiro. Se um dos operandos for real, o inteiro é promovido e o resultado é real.
- **`/` sempre dá real**, mesmo com dois inteiros (`7 / 2` = `3.5`). Isso elimina a armadilha da média inteira. O quociente inteiro se obtém com `quociente(a, b)`.
- `%` só aceita inteiros.
- `^`: inteiro com expoente inteiro dá inteiro; com qualquer real, dá real.
- `-` unário aceita inteiro ou real. `!` aceita apenas `logico`.
- `< <= > >=` valem para números e textos (textos em ordem lexicográfica). `== !=` valem para números, textos e lógicos. O resultado é sempre `logico`.
- `&& || !` só aceitam `logico`; não há "verdade" implícita de inteiros.
- `-x^2` = `-(x^2)`. `a < b < c` é erro sintático; escreve-se `a < b && b < c`.

```
seja a inteiro vale 7
seja b inteiro vale 2
seja r real vale a / b            # 3.5
seja q inteiro vale quociente(a, b)  # 3
seja m inteiro vale a % b         # 1
seja p inteiro vale b ^ 3         # 8
seja n inteiro vale -a + 1        # -6
seja ok logico vale !(a == b) && (a > 0 || b < 0)
```

---

## 5. Item III: funções nativas

**Saída** (variádica: aceita qualquer quantidade de argumentos de tipo básico, impressos em sequência sem separador):

| Função | Efeito |
|---|---|
| `exibe(a, b, ...)` | escreve os valores **sem** quebra de linha |
| `exibelinha(a, b, ...)` | escreve os valores e quebra a linha; `exibelinha()` só quebra |

Formatos de impressão: inteiro `%d`; real com 2 casas (`%.2f`); texto `%s`; lógico como `verdadeiro`/`falso`.

**Entrada** (lê da entrada padrão e ignora espaços e quebras de linha antes do valor):

| Função | Retorno |
|---|---|
| `le_inteiro()` | inteiro |
| `le_real()` | real (aceita `7` ou `7.5`) |
| `le_texto()` | texto (uma palavra, até 255 caracteres) |

**Utilidades:**

| Função | Assinatura | Descrição |
|---|---|---|
| `tamanho(v)` | vetor → inteiro | número de posições (constante em tempo de compilação) |
| `comprimento(t)` | texto → inteiro | número de caracteres |
| `raiz(x)` | real → real | raiz quadrada |
| `absoluto(x)` | inteiro → inteiro, ou real → real | valor absoluto |
| `trunca(x)` | real → inteiro | descarta a parte decimal |
| `arredonda(x)` | real → inteiro | arredonda para o inteiro mais próximo |
| `em_real(n)` | inteiro → real | conversão explícita |
| `quociente(a, b)` | inteiro, inteiro → inteiro | divisão inteira |
| `minimo(a, b)` / `maximo(a, b)` | números → número | menor ou maior; dá real se algum operando for real |
| `junta(t1, t2)` | texto, texto → texto | concatenação |

```
seja nome texto vale le_texto()
seja n inteiro vale le_inteiro()
seja x real vale le_real()
exibe("Ola, ", nome)
exibelinha("!")
exibelinha("n = ", n, ", raiz de x = ", raiz(x))
exibelinha("maior: ", maximo(n, 10), " letras: ", comprimento(nome))
exibelinha(junta("abc", "def"), " ", arredonda(2.7), " ", trunca(2.7))
```

---

## 6. Item IV: sentenças

**Atribuição** (forma única, `=` nunca atribui):
```
mude x para x + 1
mude notas[i] para 7.5
mude a.nome para "Caio"
mude turma[2].faltas para turma[2].faltas + 1
```

**Condicional** (`senao` e `senao quando` são opcionais; o `senao` aparece na mesma linha do `:]` que fecha o bloco anterior):
```
quando nota >= 7.0 [:
    exibelinha("aprovado")
:] senao quando nota >= 4.0 [:
    exibelinha("recuperacao")
:] senao [:
    exibelinha("reprovado")
:]
```

**Repetição condicional:**
```
seja i inteiro vale 1
enquanto i <= 5 [:
    exibelinha(i)
    mude i para i + 1
:]
```

**Repetição contada**, `repita N vezes [com contador]`:
- `N` é uma expressão inteira avaliada uma única vez.
- `com i` cria a variável inteira `i`, local ao laço e somente leitura, que vale 1, 2, ..., N.
- Com N ≤ 0, o corpo não executa nenhuma vez.
```
repita 3 vezes [:
    exibelinha("oi")
:]
repita tamanho(notas) vezes com i [:
    mude notas[i] para le_real()
:]
```

**Chamada de rotina** como sentença (o valor de retorno, se houver, é descartado) ou dentro de expressão:
```
exibelinha("total: ", soma(3, 4))
relatorio(notas)
```

---

## 7. Item V: rotinas, variáveis locais e globais, constantes

**Declaração:**
```
rotina <nome>(<p1> <tipo1>, <p2> <tipo2>) devolve <tipo|nada> [:
    ...
    devolve <expr>
:]
```
- Os parâmetros seguem a mesma forma da declaração, sem `seja`: `nome tipo`.
- Tipos básicos passam por valor. `vetor N de T` e registros passam por referência, com o tamanho exato.
- O retorno pode ser um tipo básico ou `nada`. Uma rotina `nada` pode usar `devolve` sozinho ou simplesmente terminar.
- É permitida recursão. As rotinas ficam no nível global e podem ser chamadas antes da linha em que são definidas, pois a análise semântica tem duas passadas.

**Constante:** `fixe <NOME> <tipo básico> vale <expr>`. Não pode ser alvo de `mude` (erro semântico).

**Escopo** (tabelas de símbolos encadeadas, Aho §2.7):
- `seja`/`fixe` fora de qualquer bloco cria uma **global**.
- Dentro de uma rotina ou de qualquer `[: :]` cria uma **local** daquele bloco.
- Cada `[: :]` abre um escopo novo. Redeclarar um nome no mesmo escopo é erro; um escopo interno pode sombrear um externo.
- Um nome só pode ser usado abaixo da linha em que foi declarado; as rotinas são a exceção.
- As sentenças do nível global executam em ordem, de cima para baixo. Não há `main` explícito.

```
fixe TAXA real vale 0.10          # constante global
seja chamadas inteiro vale 0      # variável global

rotina com_taxa(valor real) devolve real [:
    seja acrescimo real vale valor * TAXA     # local
    mude chamadas para chamadas + 1           # altera a global
    devolve valor + acrescimo
:]

rotina relatorio(precos vetor 3 de real) devolve nada [:
    repita tamanho(precos) vezes com i [:
        exibelinha("item ", i, ": ", com_taxa(precos[i]))
    :]
:]

rotina fatorial(n inteiro) devolve inteiro [:
    quando n <= 1 [:
        devolve 1
    :]
    devolve n * fatorial(n - 1)
:]

seja precos vetor 3 de real
mude precos[1] para 10.0
mude precos[2] para 20.0
mude precos[3] para 30.0
relatorio(precos)
exibelinha("chamadas: ", chamadas, "  5! = ", fatorial(5))
```

---

## 8. Os três algoritmos da aplicação

**Média de 10 números**
```
# media.caju
seja soma real vale 0.0
repita 10 vezes [:
    mude soma para soma + le_real()
:]
exibelinha("Media: ", soma / 10)
```
Entrada `1 2 3 4 5 6 7 8 9 10` → `Media: 5.50`. Validei esse programa traduzido à mão para LLVM IR e compilado com o clang 21 desta máquina; a saída foi exatamente essa.

**Maior dentre 20 números**
```
# maior.caju
seja maior real vale le_real()
repita 19 vezes [:
    seja x real vale le_real()
    quando x > maior [:
        mude maior para x
    :]
:]
exibelinha("Maior: ", maior)
```

**15 termos de Fibonacci**
```
# fibonacci.caju
seja a inteiro vale 0
seja b inteiro vale 1
repita 15 vezes [:
    exibelinha(a)
    seja proximo inteiro vale a + b
    mude a para b
    mude b para proximo
:]
```
Saída esperada: 0 1 1 2 3 5 8 13 21 34 55 89 144 233 377, um termo por linha.

---

## 9. Gramática ANTLR 4 (pronta para adaptar)

```antlr
lexer grammar CajuLexer;

SEJA:'seja'; FIXE:'fixe'; MUDE:'mude'; PARA:'para'; VALE:'vale';
INTEIRO:'inteiro'; REAL:'real'; TEXTO:'texto'; LOGICO:'logico'; NADA:'nada';
VETOR:'vetor'; DE:'de'; REGISTRO:'registro'; CAMPO:'campo';
QUANDO:'quando'; SENAO:'senao'; ENQUANTO:'enquanto';
REPITA:'repita'; VEZES:'vezes'; COM:'com';
ROTINA:'rotina'; DEVOLVE:'devolve';
VERDADEIRO:'verdadeiro'; FALSO:'falso';

ABRE  : '[:' ;
FECHA : ':]' ;

LIT_REAL    : [0-9]+ '.' [0-9]+ ;
LIT_INTEIRO : [0-9]+ ;
LIT_TEXTO   : '"' ( '\\' [nt"\\] | ~["\\\r\n] )* '"' ;
ID          : [a-zA-Z_] [a-zA-Z_0-9]* ;

IGUAL:'=='; DIF:'!='; MENOR_IG:'<='; MAIOR_IG:'>='; MENOR:'<'; MAIOR:'>';
E_LOG:'&&'; OU_LOG:'||'; NAO:'!';
MAIS:'+'; MENOS:'-'; MULT:'*'; DIVIDE:'/'; RESTO:'%'; POT:'^';
APAR:'('; FPAR:')'; ACOL:'['; FCOL:']'; VIRG:','; PONTO:'.';

NOVA_LINHA  : '\r'? '\n' ;
ESPACO      : [ \t]+ -> skip ;
COMENTARIO  : '#' ~[\r\n]* -> skip ;
TEXTO_RUIM  : '"' ~["\r\n]* ;   // string não fechada ou escape inválido: erro léxico
ERRO        : . ;               // qualquer outro símbolo: erro léxico
```

```antlr
parser grammar CajuParser;
options { tokenVocab = CajuLexer; }

programa     : NOVA_LINHA* ( itemTopo ( NOVA_LINHA+ itemTopo )* NOVA_LINHA* )? EOF ;
itemTopo     : declRegistro | declRotina | sentenca ;

declRegistro : REGISTRO ID ABRE NOVA_LINHA* declCampo ( NOVA_LINHA+ declCampo )* NOVA_LINHA* FECHA ;
declCampo    : CAMPO ID tipo ;

declRotina   : ROTINA ID APAR listaParam? FPAR DEVOLVE tipoRetorno bloco ;
listaParam   : param ( VIRG param )* ;
param        : ID tipo ;
tipoRetorno  : tipoBasico | NADA ;

tipo         : tipoBasico               # tipoSimples
             | VETOR tamanho DE tipo    # tipoVetor
             | ID                       # tipoRegistro
             ;
tamanho      : LIT_INTEIRO | ID ;       // ID = constante fixe inteira
tipoBasico   : INTEIRO | REAL | TEXTO | LOGICO ;

bloco        : ABRE NOVA_LINHA* ( sentenca ( NOVA_LINHA+ sentenca )* NOVA_LINHA* )? FECHA ;

sentenca     : declVariavel | declConstante | atribuicao | condicional
             | lacoEnquanto | lacoRepita | retorno | chamada ;

declVariavel  : SEJA ID tipo ( VALE expr )? ;
declConstante : FIXE ID tipoBasico VALE expr ;
atribuicao    : MUDE alvo PARA expr ;
alvo          : ID seletor* ;
seletor       : ACOL expr FCOL   # seletorIndice
              | PONTO ID         # seletorCampo
              ;
condicional   : QUANDO expr bloco ( NOVA_LINHA* SENAO ( bloco | condicional ) )? ;
lacoEnquanto  : ENQUANTO expr bloco ;
lacoRepita    : REPITA expr VEZES ( COM ID )? bloco ;
retorno       : DEVOLVE expr? ;
chamada       : ID APAR argumentos? FPAR ;
argumentos    : expr ( VIRG expr )* ;

expr           : disjuncao ;
disjuncao      : conjuncao ( OU_LOG conjuncao )* ;
conjuncao      : igualdade ( E_LOG igualdade )* ;
igualdade      : relacional ( ( IGUAL | DIF ) relacional )? ;
relacional     : aditiva ( ( MENOR | MENOR_IG | MAIOR | MAIOR_IG ) aditiva )? ;
aditiva        : multiplicativa ( ( MAIS | MENOS ) multiplicativa )* ;
multiplicativa : unaria ( ( MULT | DIVIDE | RESTO ) unaria )* ;
unaria         : ( MENOS | NAO ) unaria | potencia ;
potencia       : posfixa ( POT unaria )? ;      // associa à direita; aceita 2^-1
posfixa        : primaria seletor* ;
primaria       : LIT_INTEIRO | LIT_REAL | LIT_TEXTO | VERDADEIRO | FALSO
               | chamada | ID | APAR expr FPAR ;
```

**Notas de implementação:**
- `NOVA_LINHA* SENAO` aceita o `senao` tanto na mesma linha do `:]` quanto na linha seguinte, o que dá tolerância a um erro comum de LLM. O ALL(*) resolve isso porque `senao` não pode começar uma sentença.
- Blocos de uma linha, como `quando x > 0 [: mude y para 1 :]`, também são aceitos.
- Os níveis `igualdade` e `relacional` usam `?` em vez de `*`, e isso implementa a não associatividade.

**Análise semântica (Visitor, duas passadas, como na T07):**
- **Passada 1:** registra os registros e as assinaturas das rotinas.
- **Passada 2:** verifica corpos e sentenças globais, propagando o tipo `erro` para evitar cascata. Os erros semânticos verificados são:
  - nome não declarado ou redeclarado no mesmo escopo
  - atribuição a constante ou ao contador de `repita`
  - tipos incompatíveis em `mude`, `vale`, argumentos e `devolve` (só existe a promoção inteiro → real)
  - condição de `quando`/`enquanto` que não é `logico`
  - expressão de `repita` que não é inteira
  - índice que não é inteiro
  - campo inexistente
  - quantidade ou tipo de argumentos diferente da assinatura
  - rotina não `nada` sem nenhum `devolve`
  - `devolve` com valor numa rotina `nada`
  - `%` com operando real
  - tamanho de vetor que não é literal ou constante
  - atribuição de vetor ou registro inteiro
  - redeclaração de função nativa

**Formato das mensagens** (na saída padrão), por exemplo: `Erro lexico na linha 4: simbolo '@' invalido`, `Erro sintatico na linha 7: esperado ':]'`, `Erro semantico na linha 9: variavel 'soma' nao declarada`.

---

## 10. Auditoria de originalidade (uma linguagem conhecida por item, no máximo)

| Item | Sintaxe Caju | Lembra | Por que não repete em outro item |
|---|---|---|---|
| I. Tipos | `seja x inteiro vale 0`, `vetor 5 de real`, `registro Aluno [: campo nota real :]` | **Portugol/VisuAlg**, pelo vocabulário de tipos em português e pelo "vetor ... de" (no VisuAlg é `vetor[1..5] de real`). O `vale` e o `campo` não existem em nenhuma linguagem clássica | Nenhum outro item usa vocabulário ou estrutura do VisuAlg: não há `se/entao/fimse`, `para/faca`, `escreva/leia` nem `funcao/fimfuncao` |
| II. Operadores | `+ - * / % ^ == != < <= > >= && \|\| !` | **C/Java**, de forma assumida, porque é o que a LLM já gera sem errar. Há diferenças: `^` é potência (em C é xor) e `/` sempre dá real | Nenhum outro item usa sintaxe C: não há `{}`, `;`, `printf`, tipo antes do nome, `=` de atribuição nem `for(;;)` |
| III. Nativas | `exibelinha("Media: ", m)`, `le_real()` | Lembra fracamente o `writeln` do **Pascal** (lista de argumentos mista). A leitura como função que devolve valor não é do Pascal, onde `readln(x)` é procedimento | Nenhum outro item usa Pascal: não há `begin/end`, `:=`, `var x: integer` nem `array[..] of` |
| IV. Sentenças | `mude x para e`, `quando ... [: :] senao [: :]`, `enquanto c [: :]`, `repita N vezes com i [: :]` | Não corresponde a nenhuma linguagem clássica. `repita N vezes` evoca de longe o `repeat N [...]` do **Logo** | Os delimitadores `[: :]`, o `mude ... para` e o `quando` são próprios |
| V. Rotinas | `rotina f(a real) devolve real [: ... devolve x :]`, `fixe` | Parâmetro na ordem nome-tipo, como em **Go** (`func f(a float64) float64`) | Go não aparece nos demais itens: não há `func`, `var`, `:=` nem `{}`, e o retorno é a palavra `devolve` |

**Ponto de atenção:** a ordem nome-tipo aparece também na declaração `seja x inteiro`, no item I. Foi uma decisão deliberada, porque a LLM aprende uma regra só ("nome, depois tipo") que vale para variáveis, campos e parâmetros. Na defesa, o argumento é que essa ordem é a convenção interna da Caju, e as palavras que a cercam (`seja`/`vale`, `campo`, `rotina`/`devolve`) não pertencem a Go. Se o professor apontar repetição, a troca mais barata é escrever os parâmetros como `(real a, real b)`. Isso mexe só em uma regra do parser, mas aproxima o item V de C. Recomendo manter como está.

---

## 11. Riscos de a LLM errar e como a sintaxe os reduz

| Erro provável da LLM | Como a Caju previne ou ajuda a corrigir |
|---|---|
| Atribuir com `x = 5` | `=` sozinho nem é token. Se a linha começa com um ID seguido de algo que não é `(`, a mensagem sugere: "use: mude x para ..." |
| Abrir bloco com `{ }` | Erro léxico na linha, com a dica "blocos usam [: e :]" |
| Média com divisão inteira | `/` sempre dá real, então `soma / 10` está sempre certo |
| Laço infinito por esquecer o incremento | `repita N vezes` não tem incremento manual; o `enquanto` fica para casos realmente condicionais |
| Índice começando em 0 | Os exemplos usam sempre `repita tamanho(v) vezes com i` + `v[i]`. Há verificação de limite em tempo de execução (mensagem com a linha e saída com código 1) |
| `else if` / `elif` | Um único padrão, `:] senao quando c [:`, mostrado nos exemplos |
| `print("x" + n)` | `exibelinha` aceita vários argumentos de tipos diferentes, então a concatenação não é necessária |
| `and`/`or`/`not` | Os operadores lógicos são os de C, que a LLM já escreve por padrão |
| Usar `int`, `float` ou `string` | O nome vira ID, e o erro semântico diz: "tipo desconhecido 'int' (use inteiro/real/texto/logico)" |
| `;` no fim da linha | Erro léxico com a dica "Caju não usa ';'" |
| `.5` ou `5.` | A regra é escrever sempre `0.5`, e todos os exemplos têm dígitos dos dois lados do ponto |
| Usar um nome reservado (`de`, `com`, `para`, `vezes`) como variável | A lista de reservadas é curta e aparece no cartão de referência |
| `senao` em linha nova | A gramática aceita as duas posições |
| Esquecer `devolve nada` | O cabeçalho sempre exige `devolve <tipo>`, inclusive em todos os exemplos de rotina |

**Material de ensino para a LLM** (é a nota da aplicação):
1. Um cartão de referência de uma página: as 24 palavras reservadas, a tabela de operadores, as nativas e as 6 formas de sentença.
2. Os três programas da seção 8 como exemplos completos.
3. A lista "nunca faça" da tabela acima.

O prompt da aplicação deve terminar com: "responda só com o código Caju".

---

## 12. Mapeamento para LLVM IR (texto, compilado com o clang)

**Pré-requisito verificado:** esta máquina tem Apple clang 21. Por isso o IR deve usar **ponteiros opacos (`ptr`)**; a forma tipada `i8*` foi removida no LLVM 17. Compilação: `clang -Wno-override-module saida.ll -o programa`. Testei com o IR da média e funcionou.

| Construção Caju | LLVM |
|---|---|
| `inteiro` | `i32` (mesma base da T07) |
| `real` | `double`. Promoção com `sitofp`; aritmética com `fadd`/`fsub`/`fmul`/`fdiv`; comparação com `fcmp olt/ole/ogt/oge/oeq/one` |
| `/` | as duas pontas convertidas com `sitofp` e depois `fdiv` |
| `logico` | `i1` |
| `texto` | `ptr`. Literal vira `@.str.N = private unnamed_addr constant [k x i8] c"...\00"` (o tamanho k é contado em **bytes UTF-8** e os escapes viram `\0A`, `\09`, `\22`, `\5C`). Comparações usam `strcmp`; `junta` usa `malloc`+`strcpy`+`strcat`; `comprimento` usa `strlen` |
| `vetor N de T` | `[N x T]`. Local com `alloca`, global com `global [N x T] zeroinitializer`. O acesso `v[i]` calcula `sub i32 %i, 1`, chama `@caju_indice(i, N, linha)` para checar o limite e faz `getelementptr [N x T], ptr %v, i32 0, i32 %i0` |
| `registro Aluno` | `%Aluno = type { ptr, double, i32 }`. O campo k é acessado com `getelementptr %Aluno, ptr %a, i32 0, i32 k` |
| Variável global | `@x = global <T> <zero>`. A inicialização com `vale` acontece como `store` no início de `@main`, em ordem textual, o que permite inicializar com qualquer expressão |
| Variável local | `alloca` **sempre no bloco `entry` da função**, inclusive as declaradas dentro de laços, para a pilha não crescer a cada volta |
| Rotina | `define <T> @nome(...)`, ou `void` para `nada`. Vetor e registro passam como `ptr` |
| Sentenças globais | corpo de `define i32 @main()`, que termina em `ret i32 0` |
| `quando`/`enquanto` | `br i1` com rótulos únicos (`se.entao.N`, `enq.cond.N`...) |
| `repita N vezes com i` | N avaliado uma vez num temporário; contador em `alloca i32` começando em 1; `icmp sle`; incremento no fim do corpo |
| `&&`, `\|\|` | curto-circuito com `br`, guardando o resultado num `alloca i1` temporário. Isso evita `phi` e o problema de rastrear o bloco predecessor |
| `^` | `call double @pow(double, double)`, com `fptosi` quando os dois operandos são inteiros |
| `raiz`/`absoluto`/`arredonda` | `@sqrt`, `@fabs`, `@round` (a libm já vem ligada no macOS) |
| `exibe`/`exibelinha` | uma chamada a `printf` por argumento, com o formato do tipo dele (`%d`, `%.2f`, `%s`), mais `"\0A"` no final no caso de `exibelinha`. Lógico vira `select i1 %b, ptr @.verdadeiro, ptr @.falso` |
| `le_inteiro`/`le_real`/`le_texto` | funções de **prelúdio** escritas uma vez em IR e emitidas no topo de todo programa: `@caju_le_inteiro` (`scanf(" %d")`), `@caju_le_real` (`scanf(" %lf")`), `@caju_le_texto` (`malloc(256)` + `scanf(" %255s")`). A variável de leitura começa em 0, então se a entrada acabar o valor lido é 0 |

**Trecho real, já testado, do IR gerado para `exibelinha("Media: ", soma / 10)`:**
```llvm
%s2 = load double, ptr @soma
%d  = sitofp i32 10 to double
%m  = fdiv double %s2, %d
call i32 (ptr, ...) @printf(ptr @.fmt_s, ptr @.str.0)
call i32 (ptr, ...) @printf(ptr @.fmt_r, double %m)
call i32 (ptr, ...) @printf(ptr @.fmt_nl)
```

**Dificuldades previstas:**
1. **Bloco depois de `devolve`:** se houver código depois de um `devolve`, é preciso abrir um bloco novo (`morto.N:`), senão o IR fica inválido. Também é preciso emitir um `ret` padrão quando a rotina chega ao fim sem `devolve`.
2. **Tamanho dos literais de texto:** o tamanho em bytes deve ser calculado depois do encode UTF-8 e da troca dos escapes. É o erro mais comum de IR inválido.
3. **Vetor de texto:** o `zeroinitializer` gera ponteiros nulos. Um laço precisa apontá-los para `@.vazio` (`""`), ou então o `printf` deve tratar o nulo.
4. **Chamada variádica:** `printf`/`scanf` exigem a sintaxe `call i32 (ptr, ...) @printf(...)`, com o tipo da função explícito.
5. **Ordem de inicialização das globais:** uma rotina chamada no topo pode ler uma global declarada mais abaixo, que ainda não foi inicializada. A regra semântica "uso somente abaixo da declaração", aplicada também dentro das rotinas, evita isso.
6. **Rótulos e temporários únicos:** é preciso usar contadores globais no gerador e, para variáveis sombreadas, sufixos por escopo (`%x.2`).
7. **Fluxo da linha de comando:**
   - Ler o fonte da entrada padrão.
   - Havendo erro: imprimir as mensagens com as linhas e sair com código 1.
   - Sem erro: imprimir o IR na saída padrão, gravar `saida.ll` e chamar `clang` com `subprocess` para gerar o executável.
