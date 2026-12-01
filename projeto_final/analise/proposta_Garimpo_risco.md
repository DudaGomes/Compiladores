# Proposta de linguagem: **Garimpo** (risco de implementação mínimo)

Gramáticas da T07 consultadas: `/Volumes/HD duda/analisador/tarefa07/gramatica/LinguagemLexer.g4` e `LinguagemParser.g4`. A proposta mantém a arquitetura da T07: ANTLR 4 com alvo Python, Visitor semântico em duas passadas, tabelas de símbolos encadeadas, tipo `erro`, LLVM IR em texto e clang. Também mantém a quebra de linha como terminador e o comentário `#`. As escadas de precedência também são as da T07, só que com outros operadores.

---

## 1. Nome, extensão e filosofia

- **Nome:** Garimpo. **Extensão:** `.gar`
- **Filosofia:**
  1. Cada sentença é uma frase curta em português que começa por uma palavra que diz o que ela faz: `poe`, `quando`, `durante`, `cada`, `pega`, `diz`, `devolve`.
  2. Um único seletor, `@`, serve para posição de vetor e para campo de registro. Os colchetes `[ ]` ficam livres para delimitar blocos.
  3. Feita para processar dados lidos da entrada padrão: índices começam em 1, `/` sempre dá real e o laço `cada i de 1 ate N` inclui o N. São os três erros que uma LLM mais comete nesse tipo de tarefa.

---

## 2. Decisões léxicas

**Palavras reservadas** (todas minúsculas e sensíveis a maiúsculas; as que levam acento têm uma forma sem acento equivalente):

| Grupo | Palavras |
|---|---|
| Tipos | `num` `dec` `txt` `sn` |
| Declaração | `é` (ou `eh`) `molde` `fixo` `vale` |
| Atribuição | `poe` (ou `põe`) `em` |
| Controle | `quando` `contrario` (ou `contrário`) `durante` `cada` `de` `ate` (ou `até`) `passo` |
| Funções | `receita` `com` `rende` `devolve` |
| E/S nativa | `pega` `diz` |
| Utilidades nativas | `raiz` `abs` `tam` `adec` `anum` |
| Operadores-palavra | `resto` `quoc` |
| Literais | `sim` `nao` (ou `não`) |

O lexer trata cada par de alias (`é`/`eh`, `põe`/`poe`, `até`/`ate`, `não`/`nao`, `contrário`/`contrario`) como o mesmo token. Assim não há erro léxico quando a LLM tira ou põe acento.

**Identificadores:** `[a-zA-Z_][a-zA-Z0-9_]*`, só ASCII, sensíveis a maiúsculas. Por convenção, constantes vão em MAIÚSCULAS e moldes começam com maiúscula. A convenção não é verificada.

**Literais:**
- inteiro: `[0-9]+`, por exemplo `0`, `42`. O sinal negativo é o operador unário `-`.
- real: `[0-9]+ '.' [0-9]+`, por exemplo `3.14`, `0.5`. Formas como `.5` ou `5.` são inválidas.
- string: `"..."` em uma única linha, com os escapes `\n` `\t` `\"` `\\`. A string pode conter UTF-8, como em `"Média"`.
- booleano: `sim` e `nao`.

**Comentários:** `#` até o fim da linha. É o mesmo da T07; comentário não é item avaliado.

**Terminador de sentença:** a quebra de linha (`NEWLINE`), como na T07. O `;` também separa sentenças na mesma linha. Linhas em branco são permitidas.

**Blocos:** `[` ... `]`. O bloco pode ocupar várias linhas ou uma só, como em `[ poe s + x em s ]`. O `[` abre na mesma linha do cabeçalho.

**Tokens de "hábito"** (reconhecidos só para dar um erro léxico com dica): `&&` `||` `==` `!=` `!` `{` `}` `%` `:=`. Por exemplo: `ERRO LEXICO linha 4: '&&' nao existe em Garimpo; use /\`. O `.` solto também é erro, com a dica "use @ para campo".

---

## 3. Item I: tipos básicos e derivados

Forma da declaração: `nome é tipo [vale expr]`. Sem `vale`, a variável começa zerada (0, 0.0, `""` ou `nao`).

| Tipo | Significado | Exemplo |
|---|---|---|
| `num` | inteiro de 64 bits | `idade é num vale 18` |
| `dec` | real (double) | `media é dec` |
| `txt` | string | `nome é txt vale "Ana"` |
| `sn` | booleano (sim/não) | `achou é sn vale nao` |
| vetor | `N tipo` (tamanho antes do tipo, 1D) | `notas é 10 dec` |
| registro | `molde Nome [ campos ]` | ver abaixo |

```
# tipos básicos
idade  é num vale 18
altura é dec vale 1.75
nome   é txt
ativo  é sn vale sim

# vetores: "notas é 10 dec" se lê "notas são 10 decimais"
fixo QTD vale 20
notas  é 10 dec
nums   é QTD num          # o tamanho pode ser uma constante num
nomes  é 5 txt

# registro (molde)
molde Aluno [
    nome é txt
    nota é dec
    ok   é sn
]
a     é Aluno
turma é 30 Aluno          # vetor de registros

# seleção com @: posição (de 1 a N) ou campo
poe 7.5   em notas@1
poe "Ana" em a@nome
poe 9.0   em turma@3@nota
poe 0     em nums@(i + 1) # expressão no índice exige parênteses
```

Regras semânticas:
- O índice vai de 1 a N e é verificado em tempo de execução.
- Não há atribuição de vetor ou registro inteiro, só de elemento ou campo.
- Um molde pode ter campos básicos e vetores 1D. Molde dentro de molde não é permitido.
- `@ID` é decidido pelo tipo da base: se a base é vetor, `ID` é uma variável usada como índice; se a base é molde, `ID` é um nome de campo.

---

## 4. Item II: operadores

| Nível (1 = mais forte) | Operadores | Aridade | Associatividade | Tipos |
|---|---|---|---|---|
| 1 | `( )` `f(...)` `x@sel` | posfixo | esquerda | — |
| 2 | `^` (potência) | binário | **direita** | num/dec → **dec** |
| 3 | `-` `+` (sinal), `raiz` `abs` `tam` `adec` `anum` | unário prefixo | direita | ver item III |
| 4 | `*` `/` `resto` `quoc` | binário | esquerda | `*`: num×num→num, senão dec; `/`: **sempre dec**; `resto`, `quoc`: só num→num |
| 5 | `+` `-` | binário | esquerda | num×num→num, senão dec |
| 6 | `<` `<=` `>` `>=` `=` `~=` | binário | **não associativo** | num/dec misturáveis; txt com txt (lexicográfico); `=` e `~=` também em sn → **sn** |
| 7 | `~` (não lógico) | unário prefixo | direita | sn→sn |
| 8 | `/\` (e lógico) | binário | esquerda | sn×sn→sn |
| 9 | `\/` (ou lógico) | binário | esquerda | sn×sn→sn |

Exemplos:
```
poe -2 ^ 2 em r          # -(2^2) = -4.0
poe 2 ^ 3 ^ 2 em r       # 2^(3^2) = 512.0
poe 17 quoc 5 em q       # 3
poe 17 resto 5 em m      # 2
poe 7 / 2 em d           # 3.5 (sempre dec)
poe ~ x > 10 em f        # ~(x > 10): o ~ fica abaixo da comparação
poe (x >= 0) /\ (x <= 10) \/ ~ achou em ok
poe nome ~= "fim" em continua
```

Mais regras:
- Conversão implícita só de num para dec: em aritmética, atribuição e argumento. De dec para num é preciso `anum`.
- Condição precisa ser `sn`. Não existe "verdade" de inteiro.
- `/\` e `\/` avaliam os dois lados (não há curto-circuito, e isso está documentado). Fica mais simples gerar LLVM com `and i1` e `or i1`.

---

## 5. Item III: funções nativas

**Entrada: `pega alvo, alvo, ...`** é uma sentença. Lê conforme o tipo de cada alvo:

| Tipo do alvo | Leitura |
|---|---|
| num | inteiro (`%lld`) |
| dec | real (`%lf`; aceita `7` ou `7.5`) |
| txt | o resto da linha, sem espaços iniciais |
| sn | erro semântico |

```
pega idade
pega nome, altura
pega notas@i
pega a@nome
```

**Saída: `diz expr, expr, ... [...]`** é uma sentença. Escreve os valores um depois do outro, sem separador, e termina com quebra de linha. Um `...` no fim suprime a quebra.

| Tipo | Formato |
|---|---|
| num | `%lld` |
| dec | `%.2f` |
| txt | `%s` |
| sn | `sim` / `nao` |

```
diz "Olá, ", nome, "!"            # Olá, Ana!
diz "Media: ", soma / 10          # Media: 5.50
diz "Valores: " ...               # sem quebra de linha
diz x, " " ...
diz                               # só a quebra de linha
```

**Utilidades** (operadores prefixos de palavra, aplicados sem parênteses no nível 3; `raiz(x)` também funciona porque `(x)` é um primário):

| Nativa | Recebe → devolve | Exemplo |
|---|---|---|
| `raiz x` | num/dec → dec | `poe raiz 16 em r` (4.0) |
| `abs x` | num→num, dec→dec | `poe abs (a - b) em d` |
| `tam x` | vetor → num (tamanho), txt → num (bytes) | `cada i de 1 ate tam notas [ ... ]` |
| `adec x` | num → dec | `poe adec total em t` |
| `anum x` | dec → num (trunca) | `poe anum 7.9 em k` (7) |

---

## 6. Item IV: sentenças

**Atribuição:** `poe expr em alvo`. O alvo pode ser variável, elemento ou campo.
```
poe 0 em soma
poe soma + x em soma
poe notas@i * 2 em notas@i
poe "aprovado" em turma@k@situacao
```

**Condicional:** `quando cond [ ... ] contrario [ ... ]`. Para encadear, use `contrario quando ...`. O `contrario` pode vir na mesma linha do `]` ou na linha seguinte.
```
quando media >= 7 [
    diz "aprovado"
] contrario quando media >= 4 [
    diz "recuperacao"
] contrario [
    diz "reprovado"
]
```

**Repetição enquanto:** `durante cond [ ... ]`
```
poe 1 em k
durante k <= 100 /\ ~ achou [
    poe k * 2 em k
]
```

**Repetição contada:** `cada var de inicio ate fim [passo ±literal] [ ... ]`.
- O limite final é inclusivo.
- `var` é declarada automaticamente como `num`, local ao laço.
- `inicio` e `fim` são avaliados uma vez só.
- O `passo` é um literal inteiro, por padrão 1. Por ser literal, o sinal é conhecido na compilação e decide se a comparação é `<=` ou `>=`.
```
cada i de 1 ate 10 [ pega notas@i ]
cada i de 10 ate 1 passo -1 [ diz notas@i ]
```

**Chamada de função:** `nome(arg, arg)`. Pode ser usada como sentença (o valor é descartado) ou dentro de expressão.
```
mostra_turma(turma)
poe media(notas) em m
diz "Fat: ", fatorial(5)
```

---

## 7. Item V: funções, variáveis locais e globais, constantes

- **Função:** `receita nome [com p é tipo, p é tipo] [rende tipoBásico] [ ... ]`
  - Sem `com`, a receita não tem parâmetros. Sem `rende`, é um procedimento.
  - `devolve expr` retorna o valor; `devolve` sozinho encerra um procedimento.
  - Só tipos básicos podem ser retornados.
  - Parâmetros de vetor ou molde são passados **por referência** e o tamanho do vetor precisa casar exatamente com o do argumento.
  - Recursão é permitida. Receitas podem ser chamadas antes da declaração, porque a 1ª passada coleta as assinaturas.
- **Global:** toda declaração no nível do programa, fora de qualquer `[ ]`.
- **Local:** toda declaração dentro de um bloco, com escopo de bloco (tabelas encadeadas). A local sombreia a global. Redeclarar no mesmo escopo é erro.
- **Constante:** `fixo NOME vale literal`. O tipo vem do literal (`20` é num, `0.1` é dec, `"x"` é txt, `sim` é sn). Pode ser global ou local. Atribuir a uma constante é erro semântico. O valor entra direto no código onde a constante é usada (constant folding).
- **Programa:** as sentenças do nível do programa formam o `main`, executado na ordem do texto, como um script. Variáveis precisam ser declaradas antes do uso.

```
fixo TAXA vale 0.1             # constante global
total é dec                    # variável global

receita aplica com valor é dec rende dec [
    extra é dec                # local
    poe valor * TAXA em extra
    poe total + valor + extra em total   # altera a global
    devolve valor + extra
]

receita media com v é 5 dec rende dec [
    s é dec                    # local
    cada i de 1 ate tam v [ poe s + v@i em s ]
    devolve s / tam v
]

molde Aluno [
    nome é txt
    nota é dec
]

receita aprovado com al é Aluno rende sn [
    fixo CORTE vale 7.0        # constante local
    devolve al@nota >= CORTE
]

receita fatorial com n é num rende num [
    quando n <= 1 [ devolve 1 ]
    devolve n * fatorial(n - 1)
]

receita saudacao com quem é txt [
    diz "Oi, ", quem
]

# programa principal
vals é 5 dec
cada i de 1 ate 5 [ pega vals@i ]
diz "Media: ", media(vals)
diz "Com taxa: ", aplica(100.0), "  total=", total
x é Aluno
poe "Bia" em x@nome
poe 8.5 em x@nota
diz x@nome, " aprovado? ", aprovado(x)
diz "5! = ", fatorial(5)
saudacao("turma")
```

---

## 8. Os 3 algoritmos da aplicação

**(1) Média de 10 números lidos da entrada**
```
soma é dec
x é dec
cada i de 1 ate 10 [
    pega x
    poe soma + x em soma
]
diz "Media: ", soma / 10
```

**(2) Maior dentre 20 números lidos**
```
fixo QTD vale 20
maior é dec
x é dec
pega maior
cada i de 2 ate QTD [
    pega x
    quando x > maior [
        poe x em maior
    ]
]
diz "Maior: ", maior
```

**(3) 15 termos de Fibonacci**
```
fixo N vale 15
a é num
b é num vale 1
t é num
cada i de 1 ate N [
    diz a
    poe a + b em t
    poe b em a
    poe t em b
]
```
A saída do (3) é 0 1 1 2 3 5 8 ... 377, um valor por linha.

---

## 9. Gramática (EBNF pronta para ANTLR 4)

**Lexer** (as palavras reservadas vêm antes de `ID`):
```
E_TIPO:'é'|'eh';  MOLDE:'molde'; FIXO:'fixo'; VALE:'vale';
POE:'poe'|'põe';  EM:'em';  QUANDO:'quando';  CONTRARIO:'contrario'|'contrário';
DURANTE:'durante'; CADA:'cada'; DE:'de'; ATE:'ate'|'até'; PASSO:'passo';
RECEITA:'receita'; COM:'com'; RENDE:'rende'; DEVOLVE:'devolve';
PEGA:'pega'; DIZ:'diz'; RAIZ:'raiz'; ABS:'abs'; TAM:'tam'; ADEC:'adec'; ANUM:'anum';
RESTO:'resto'; QUOC:'quoc'; SIM:'sim'; NAO:'nao'|'não';
NUM:'num'; DEC:'dec'; TXT:'txt'; SN:'sn';
ID:[a-zA-Z_][a-zA-Z_0-9]*;  REAL_LIT:[0-9]+'.'[0-9]+;  INT_LIT:[0-9]+;
STRING:'"' ( '\\' [nt"\\] | ~["\\\r\n] )* '"';
RETIC:'...'; AND:'/\\'; OR:'\\/'; NE:'~='; NOT:'~';
LE:'<='; GE:'>='; LT:'<'; GT:'>'; EQ:'='; POT:'^';
PLUS:'+'; MINUS:'-'; TIMES:'*'; DIV:'/'; AT:'@';
LBRACK:'['; RBRACK:']'; LPAREN:'('; RPAREN:')'; COMMA:','; SEMI:';';
ERR_HABITO:'&&'|'||'|'=='|'!='|'!'|'{'|'}'|'%'|':=';   // erro léxico com dica
NEWLINE:'\r'? '\n';  WS:[ \t\r]+ -> skip;  COMMENT:'#' ~[\r\n]* -> skip;
ERR_CHAR: . ;                                          // qualquer outro caractere
```
`ERR_HABITO` precisa vir antes de `EQ` e `NOT`, para `==` e `!=` serem pegos inteiros. Pela regra do lexema mais longo, `~=` ganha de `~` e `/\` ganha de `/`.

**Parser:**
```
programa    : sep* (itemTopo (sep+ itemTopo)*)? sep* EOF ;
sep         : NEWLINE | SEMI ;
itemTopo    : declMolde | declReceita | comando ;

declMolde   : MOLDE ID LBRACK sep* campo (sep+ campo)* sep* RBRACK ;
campo       : ID E_TIPO tipo ;
declReceita : RECEITA ID (COM param (COMMA param)*)? (RENDE tipoBasico)? bloco ;
param       : ID E_TIPO tipo ;

tipo        : tamanho tipoElem        # tipoVetor
            | tipoElem                # tipoSimples ;
tamanho     : INT_LIT | ID ;          // ID = constante fixo num
tipoElem    : tipoBasico | ID ;       // ID = nome de molde
tipoBasico  : NUM | DEC | TXT | SN ;

bloco       : LBRACK sep* (comando (sep+ comando)*)? sep* RBRACK ;

comando     : declVar | declConst | atribuicao | condicional | enquanto
            | paraCada | leitura | escrita | retorno | chamada ;
declVar     : ID E_TIPO tipo (VALE expr)? ;
declConst   : FIXO ID VALE literalConst ;
literalConst: MINUS? (INT_LIT | REAL_LIT) | STRING | SIM | NAO ;
atribuicao  : POE expr EM alvo ;
alvo        : ID (AT seletor)* ;
seletor     : INT_LIT | ID | LPAREN expr RPAREN ;
condicional : QUANDO expr bloco (NEWLINE* CONTRARIO (condicional | bloco))? ;
enquanto    : DURANTE expr bloco ;
paraCada    : CADA ID DE expr ATE expr (PASSO MINUS? INT_LIT)? bloco ;
leitura     : PEGA alvo (COMMA alvo)* ;
escrita     : DIZ (expr (COMMA expr)*)? RETIC? ;
retorno     : DEVOLVE expr? ;
chamada     : ID LPAREN (expr (COMMA expr)*)? RPAREN ;

expr        : ouLogico ;
ouLogico    : eLogico (OR eLogico)* ;
eLogico     : negacao (AND negacao)* ;
negacao     : NOT negacao | relacao ;
relacao     : aditiva ((LT|LE|GT|GE|EQ|NE) aditiva)? ;
aditiva     : multiplicativa ((PLUS|MINUS) multiplicativa)* ;
multiplicativa : unaria ((TIMES|DIV|RESTO|QUOC) unaria)* ;
unaria      : (MINUS|PLUS|RAIZ|ABS|TAM|ADEC|ANUM) unaria | potencia ;
potencia    : posfixa (POT unaria)? ;               // associa à direita
posfixa     : primaria (AT seletor)* ;
primaria    : INT_LIT | REAL_LIT | STRING | SIM | NAO
            | chamada | ID | LPAREN expr RPAREN ;
```

Por que não há ambiguidade:
- Toda sentença começa por palavra-chave, exceto duas que começam por `ID`: a declaração (`ID é`) e a chamada (`ID (`). Para separá-las basta olhar o 2º token (LL(2)).
- Como `[` não é operador de expressão, a expressão de `quando`, `durante` e `cada` termina sozinha no `[`.
- O `contrario` depois de quebras de linha é resolvido pela predição adaptativa do ANTLR, que olha adiante até achar `CONTRARIO`.
- Não há "else pendente", porque os blocos são obrigatórios.

---

## 10. Auditoria de originalidade

| Item | Sintaxe | Lembra | Linguagem "ocupada" |
|---|---|---|---|
| I | `x é num`, `v é 10 dec`, `molde Nome [ ... ]`, seleção `v@i` / `r@campo` | Nenhuma linguagem conhecida. Tamanho antes do tipo, `é` como anotação e `@` para índice e campo não existem em C, Pascal, Python, Java, Go ou Kotlin. | — |
| II | `+ - * /`, `^`, `~=`, `~`, `/\`, `\/`, `resto`, `quoc`, `=` como igualdade | `^` e `~=` lembram **Lua/MATLAB**. `/\` e `\/` são notação de lógica matemática (só a obscura TLA+ usa). `resto`/`quoc` são próprios. `+ - * /` é notação matemática universal. | Lua |
| III | `pega x, y` e `diz a, b ...` como sentenças; `raiz x`, `tam v` como aplicação prefixa sem parênteses | `INPUT`/`PRINT` do **BASIC** (o `...` final faz o papel do `;` do BASIC). Aplicação sem parênteses lembra **Haskell/ML**. | BASIC, Haskell |
| IV | `poe e em x`, `quando ... [ ] contrario [ ]`, `durante c [ ]`, `cada i de 1 ate N [ ]`, `f(a, b)` | `put x into y` do **HyperTalk**. `de 1 ate N` lembra levemente o **Portugol**. A chamada `f(a,b)` lembra **C/Python**. | HyperTalk, Portugol, C/Python |
| V | `receita f com a é num rende dec [ devolve ... ]`, `fixo X vale 20`, global = nível do programa | Nenhuma linguagem direta: parâmetros com `com`, sem parênteses, e retorno com `rende`/`devolve`. | — |

Cuidados para nenhuma linguagem aparecer em dois itens:
- Os exemplos de III usam `raiz x`, sem parênteses, para não parecer chamada C.
- V declara parâmetros com `com ...`, sem parênteses, para não repetir o C da chamada do item IV.
- Não se usa `e`/`ou`/`nao` nem `<-`/`se`/`enquanto`/`para`/`leia`/`escreva` como operadores ou comandos, para não repetir o Portugol fora do IV.
- Não se usa `:` em declaração, para não lembrar Pascal, Kotlin ou TypeScript.

Riscos que sobram:
- O professor pode associar `=` como igualdade ao BASIC, que já está no III. Defesa: é a notação matemática, e Pascal e SQL também usam.
- `[ ]` como bloco aparece em I, IV e V e lembra Smalltalk/Logo. Defesa: é o delimitador único da própria linguagem, não um construto de item. Se quiserem eliminar o risco, a troca para `:: ... ;;` custa só duas regras do lexer.

---

## 11. Riscos de erro de uma LLM e como a sintaxe os reduz

| Erro típico | Como a Garimpo trata |
|---|---|
| Escrever `x = 5` ou `x := 5` | A atribuição começa com `poe`. `=` é igualdade e `:=` é token de hábito com dica, então o erro sai com linha e a correção sugerida. |
| Indexar a partir de 0 / `for i in range(10)` | Índice de 1 a N com `cada i de 1 ate 10` inclusivo, que é a leitura natural de "10 números". Fora da faixa dá erro de execução com a linha, nunca lixo silencioso. |
| Divisão inteira na média (`soma/10` truncado) | `/` sempre dá dec. Para inteiro existe `quoc`. |
| Esquecer de declarar o contador do laço | `cada` declara a variável sozinho. |
| Usar `&&`, `||`, `!`, `==`, `{ }`, `%` | Erro léxico com a dica exata (`use /\`, `use [ ]`, `use resto`...). |
| `else` na linha de baixo do `]` | A gramática aceita `NEWLINE*` antes de `contrario`. |
| Tirar ou pôr acento (`e`/`é`, `poe`/`põe`, `ate`/`até`) | Aliases no lexer. O `é` sem acento é escrito `eh`. |
| `v@i+1` querendo `v@(i+1)` | Regra documentada: `@` pega só um átomo. O prompt da aplicação traz o exemplo `v@(i+1)`. |
| Concatenar texto com `+` | Erro semântico com a dica "use vírgulas no diz". Não é preciso concatenar, porque `diz` aceita uma lista. |
| `if x:` com inteiro como condição | Erro semântico "condição deve ser sn". |
| Usar `print`/`input`/`printf` | São ID não declarados: erro semântico "função 'print' não existe; use diz". A tabela global pode ter uma lista de nomes comuns para dar essa dica. |

Para o prompt da aplicação (item 3.3): colar a seção 2, as tabelas das seções 3 a 7 e um programa completo de exemplo. A sintaxe tem poucas formas e todas são posicionais e fixas, o que favorece cópia fiel pela LLM.

---

## 12. Mapeamento para LLVM IR (opaque pointers, `ptr`)

Use `ptr`, e não `i8*`: o Apple clang 15 ou mais novo exige opaque pointers.

**Tipos:**

| Garimpo | LLVM |
|---|---|
| `num` | `i64` |
| `dec` | `double` |
| `sn` | `i1` |
| `txt` | `ptr` |
| vetor | `[N x T]` |
| molde | `%molde.Nome = type { ... }`, por exemplo `%molde.Aluno = type { ptr, double }` |

**Armazenamento:**
- Globais: `@g.x = global i64 0` ou `zeroinitializer`. O `vale` vira um `store` no `main`, no ponto da declaração.
- Locais: todo `alloca` vai para o bloco de entrada da função, inclusive variável de `cada` e de blocos internos. Isso evita o estouro de pilha de um `alloca` dentro de laço.
- Parâmetros básicos: `alloca` + `store` (podem ser reatribuídos).
- Vetor e molde como parâmetro: chegam como `ptr` e são usados direto no GEP.
- Constantes `fixo`: são substituídas pelo literal (folding) e não ocupam memória.

**Seleção `@`** (1-based, com verificação de índice):
```
%k  = sub i64 %i, 1
%ok = icmp ult i64 %k, 10                 ; unsigned também pega negativo
br i1 %ok, label %idx.ok, label %idx.err
idx.err: call void @__gar_indice(i64 7, i64 %i)   ; linha 7: imprime erro e chama exit(1)
         unreachable
idx.ok:  %p = getelementptr [10 x double], ptr %notas, i64 0, i64 %k
```
O campo é acessado com `getelementptr %molde.Aluno, ptr %a, i32 0, i32 1`.

**Strings:**
- Cada literal vira `@.str.N = private unnamed_addr constant [L x i8] c"...\00"`.
- O tamanho L é contado em **bytes UTF-8** + 1: `"Média"` tem 7 bytes.
- Escapes saem em hexadecimal (`\0A`, `\22`, `\5C`).
- Comparação de txt usa `strcmp` + `icmp`. `tam` de txt usa `strlen`.

**Entrada:** `declare i32 @scanf(ptr, ...)`
- num: `call i32 (ptr, ...) @scanf(ptr @.fmt.lld, ptr %x)` com `" %lld"`.
- dec: `" %lf"`.
- txt: `%b = call ptr @malloc(i64 256)` seguido de `scanf(" %255[^\n]", %b)`, guardando `%b` na variável.

**Saída:** `declare i32 @printf(ptr, ...)`, com um `printf` por argumento do `diz`.
- num: `"%lld"`.
- dec: `"%.2f"` (o double vai direto no varargs).
- txt: `"%s"`.
- sn: `select i1 %v, ptr @.str.sim, ptr @.str.nao` e depois `"%s"`.
- No fim, `"\n"`, a não ser que haja `...`.

**Utilidades:**
- `raiz`: `@llvm.sqrt.f64`. `^`: `@llvm.pow.f64` (os dois lados convertidos com `sitofp`).
- `abs`: `@llvm.fabs.f64` para dec, ou `select` com `sub 0,x` para num.
- `adec`: `sitofp`. `anum`: `fptosi`. `tam` de vetor: a constante N.

**Controle de fluxo:**
- `quando`: `br i1` para `then`/`else`/`fim`.
- `durante`: blocos `cond` → `corpo` → `cond`.
- `cada`: `inicio` e `fim` guardados em temporários; teste `icmp sle` (ou `sge` com passo negativo); `add` do passo.
- `/\` e `\/`: `and i1`/`or i1`. `~`: `xor i1 %v, true`.

**Funções:**
- Nomes ganham prefixo, como em `define double @r.media(ptr %v)`, para não colidir com `main`, `printf` e outros da libc.
- `main` é `define i32 @main()` com as sentenças do nível do programa e termina em `ret i32 0`.

**Linha de comando:** `python3 garimpo.py < prog.gar`
- Com erro: escreve na saída padrão `ERRO LEXICO|SINTATICO|SEMANTICO na linha L: mensagem` e sai com código 1. O semântico lista todos os erros, usando o tipo `erro` para não haver cascata.
- Sem erro: imprime a IR e roda `clang prog.ll -o prog`. Depois, `./prog < dados.txt`.
- O Python deve ler a entrada com `sys.stdin.reconfigure(encoding="utf-8")` por causa do `é`.

**Dificuldades previstas:**
1. **Bloco já terminado:** depois de `devolve` no meio de um bloco, ainda vem código. É preciso abrir um bloco novo (`%dead.N:`) ou parar de emitir instruções até o próximo rótulo. Em receita com `rende` sem `devolve` no fim, emitir `ret` de zero.
2. **Promoção num→dec:** `sitofp` é inserido em cada ponto (argumento, atribuição, operando misto). Convém centralizar numa função `converte(valor, de, para)`.
3. **Varargs:** `printf` e `scanf` precisam da assinatura explícita `call i32 (ptr, ...)`. No arm64 do macOS, `double` em varargs funciona direto. Sempre usar `%lld` para `i64`.
4. **Bytes de string:** errar o tamanho de `[L x i8]` por causa de acento faz o clang recusar a IR. É preciso contar em bytes.
5. **Molde e vetor por referência:** a 1ª passada precisa registrar os moldes (`%molde.X`) antes de emitir qualquer função que os use. Os tipos são emitidos no topo do módulo.
6. **Ordem:** receitas podem ser usadas antes de declaradas (1ª passada). Variáveis não. Assim a 2ª passada da T07 serve como está.
