# Recomendação final: linguagem **Quipo** (versão consolidada)

Conferido nesta máquina em 28/11:
- O Apple clang 21.0.0 compila e roda IR com ponteiros opacos (`ptr`). Usei como teste o laço da média com `scanf`/`printf` e a saída foi `5.50`.
- O clang **recusa** um literal `"Média"` declarado como `[8 x i8]`. O tamanho correto é `[7 x i8]`, porque o UTF-8 conta bytes.
- **O módulo Python `antlr4` não está instalado** e não há jar do ANTLR. O Java 21 está presente.
- No disco existem só `tarefa07/` (apenas a pasta `gramatica`) e o PDF.

---

## (A) Resumo do projeto e da tensão central

A dupla precisa criar uma linguagem própria, voltada a processamento de dados e fácil de uma LLM aprender. Também precisa escrever o compilador dela: ANTLR 4 com Python, análise semântica, geração de LLVM IR e clang. O compilador lê o fonte da stdin, escreve os erros com a linha na stdout e, quando não há erro, imprime a IR e gera o executável.

| Etapa | Valor | Data |
|---|---|---|
| Especificação | 2,0 (itens I a V, 0,4 cada) | entrega em 30/11 |
| Desenvolvimento | 6,0 | apresentação em 01 ou 03/12, entrega em 04/12 |
| Aplicação: a LLM escreve 3 algoritmos | 2,0 | apresentação em 08 ou 10/12, PDF em 11/12 |

**A tensão central:** a especificação ganha nota quanto mais diferente for das linguagens clássicas, e perde 0,2 cada vez que a sintaxe de uma mesma linguagem conhecida aparece em dois itens. Já a aplicação perde 0,2 por erro de compilação do código escrito pela LLM, e a LLM erra mais quanto mais estranha for a linguagem.

**Princípio adotado: forma nova, estrutura familiar.** Palavras-chave, delimitadores, atribuição e operadores lógicos são próprios. Ficam familiares a precedência matemática, os parênteses, as aspas, o ponto decimal, uma sentença por linha e o `/` com o sentido da matemática. Cada coisa tem **uma única forma** de escrever. Um símbolo conhecido nunca ganha outro sentido. Os erros típicos de LLM recebem **mensagem com dica de correção**.

**Base escolhida: a proposta Quipo**, que teve a maior originalidade e a especificação mais madura. Recebe enxertos da Garimpo: quebra de linha como terminador (como na T07), `/\ \/ ~`, tokens de hábito com dica e `durante`. Da Caju vem o curto-circuito com `alloca i1`. Da Mosaico vem o plano de corte de escopo. As falhas que os juízes apontaram foram corrigidas:
- não há mais `.` terminador, então o problema do `>>.` desaparece;
- o conflito entre `é` e `e` some, porque `e` deixa de ser operador;
- o Portugol foi retirado dos itens II e IV;
- o curto-circuito não usa `phi`;
- os literais de texto passam a ser contados em bytes;
- `v@i-1` virou erro.

---

## (B) A linguagem Quipo

**Nome:** Quipo (de *quipu*, as cordas com nós que os incas usavam para registrar dados). **Extensão:** `.qpo`. **Compilador:** `./quipo < programa.qpo`.

### B.0 Decisões léxicas (globais, não pertencem a nenhum item)

| Elemento | Regra |
|---|---|
| Codificação | UTF-8. O compilador normaliza a entrada para NFC e converte `\r\n` e `\r` em `\n` |
| Terminador de sentença | **quebra de linha**: uma sentença por linha, como na T07. Linhas em branco são livres. Não existe `;` |
| Blocos | `<<` abre e `>>` fecha, em todas as construções compostas (`quando`, `durante`, `conte`, `receita`, `ficha`). O `<<` fica na linha do cabeçalho. Bloco de uma linha é permitido: `quando n <= 1 << devolva 1 >>` |
| Comentário | `#` até o fim da linha (o mesmo da T07) |
| Identificador | `[\p{L}_][\p{L}\p{Nd}_]*`. Aceita acento (`média`, `próximo`), diferencia maiúsculas e não pode ser palavra-chave nem nome de nativa |
| Literal inteiro | `[0-9]+`, por exemplo `0`, `42`. O negativo é o operador unário: `-5` |
| Literal real | `[0-9]+ '.' [0-9]+`, com dígitos dos dois lados: `3.14`, `0.5`, `10.0`. São inválidos `.5`, `5.` e `3,14` |
| Literal texto | `"..."` numa linha só. Escapes: `\n` `\t` `\"` `\\`. Outro escape gera erro léxico, e texto sem fechamento também |
| Literal lógico | `verdade`, `mentira` |

**Palavras-chave (25).** As formas com acento e sem acento são o mesmo token.

| Grupo | Palavras |
|---|---|
| Tipos | `inteiro` `real` `texto` `logico`/`lógico` `fileira` `ficha` |
| Declaração | `é`/`eh`/`e` `vale` `fixo` `em` `de` |
| Atribuição | `recebe` |
| Controle | `quando` `contrario`/`contrário` `durante` `conte` `pulando` |
| Funções | `receita` `usa` `dá`/`da` `devolva` |
| Literais | `verdade` `mentira` |
| Operadores em palavra | `quociente` `resto` |

**Tokens de hábito.** São reconhecidos só para gerar um erro léxico com dica:

| Escrito | Dica |
|---|---|
| `==` | use `=` |
| `!=` | use `~=` |
| `&&` | use `/\` |
| `\|\|` | use `\/` |
| `!` | use `~` |
| `{` `}` | blocos usam `<< >>` |
| `;` | uma sentença por linha |
| `:=` | use `recebe` |
| `%` | use `resto` |

**Nomes de nativas** (não podem ser redeclarados): `mostre` `exiba` `pegue_inteiro` `pegue_real` `pegue_texto` `tamanho` `comprimento` `raiz` `absoluto` `inteiro_de`.

### B.1 Item I: tipos básicos e derivados

Forma única: `nome é TIPO [vale EXPR]`, com uma variável por linha. Sem `vale`, a variável começa zerada: `0`, `0.0`, `""` ou `mentira`.

| Tipo | Escrita | Exemplo |
|---|---|---|
| inteiro (32 bits) | `inteiro` | `idade é inteiro vale 20` |
| real (double) | `real` | `altura é real vale 1.75` |
| string | `texto` | `nome é texto vale "Ana"` |
| lógico | `logico` | `ativo é logico vale verdade` |
| vetor 1-D | `fileira de N T` | `notas é fileira de 10 real` |
| registro | `ficha Nome << campos >>` | ver abaixo |

```
idade é inteiro vale 20
altura é real vale 1.75
nome é texto vale "Ana"
ativo é logico vale verdade
TAM é inteiro fixo em 5            # constante (ver item V) que pode dar o tamanho
notas é fileira de TAM real        # posições de 1 a 5, todas valendo 0.0

ficha Aluno <<                     # ficha só pode ser declarada no nível global
    nome é texto
    nota é real
    provas é fileira de 3 real
>>
a é Aluno
turma é fileira de 30 Aluno        # fileira de fichas

notas@1 recebe 9.5                 # posição: @  (de 1 a N, verificada em execução)
notas@(TAM) recebe 7.0             # expressão como índice vai entre parênteses
a:nome recebe "Bia"                # campo: :
a:provas@2 recebe 8.0
turma@3:nota recebe 6.5
```

**Regras:**
- O índice começa em 1 e é verificado em execução. Fora da faixa, o programa imprime o erro com a linha e sai com código 1.
- O índice sem parênteses só pode ser um literal ou um nome. **`v@i-1` é erro** (`v@i` seguido de operador colado, sem espaço); escreva `v@(i-1)` ou `v@i - 1`.
- O tamanho da fileira é um literal inteiro positivo ou uma constante inteira.
- Os elementos de uma fileira são de tipo básico ou ficha. **Não há fileira de fileira.**
- Os campos de uma ficha são de tipo básico ou fileira de básico. **Não há ficha dentro de ficha.**
- Não se atribui fileira ou ficha inteira, só elemento ou campo.

### B.2 Item II: operadores e precedência

Da precedência mais forte (1) para a mais fraca (10):

| Nível | Operador | Aridade | Associatividade | Tipos aceitos → resultado |
|---|---|---|---|---|
| 1 | `( )`, chamada `f[...]`, posição `v@i`, campo `p:c` | pós-fixo | esquerda | — |
| 2 | `^` potência | binário | **direita** | inteiro^inteiro → inteiro (expoente negativo gera erro de execução); com real → real |
| 3 | `-` troca de sinal | unário | direita | inteiro → inteiro, real → real |
| 4 | `*`, `/`, `quociente`, `resto` | binário | esquerda | `*`: inteiro se os dois forem inteiros, senão real. **`/` sempre dá real.** `quociente` e `resto` só aceitam inteiros (divisor 0 gera erro de execução) |
| 5 | `+`, `-` | binário | esquerda | inteiro se os dois forem inteiros, senão real |
| 6 | `<` `<=` `>` `>=` | binário | **não associativo** (`a<b<c` é erro sintático) | números (com promoção) ou textos (ordem do `strcmp`) → logico |
| 7 | `=` `~=` | binário | **não associativo** | mesmo tipo, com promoção inteiro→real; texto compara o conteúdo → logico |
| 8 | `~` (não) | unário | direita | logico → logico |
| 9 | `/\` (e) | binário | esquerda, **curto-circuito** | logico → logico |
| 10 | `\/` (ou) | binário | esquerda, **curto-circuito** | logico → logico |

- **Conversão implícita:** só de inteiro para real (em expressão mista, atribuição, argumento e retorno). De real para inteiro, só com `inteiro_de[x]`.
- **`=` sempre compara e nunca atribui.**
- Não existe "verdade" de inteiro: uma condição precisa ser `logico`.
- `-2 ^ 2` vale `-(2^2)`, que é `-4`. `~ a > b` vale `~(a > b)`.

```
r é real vale 7 / 2                 # 3.5
q é inteiro vale 7 quociente 2      # 3
m é inteiro vale 7 resto 2          # 1
p é inteiro vale 2 ^ 3 ^ 2          # 512  (2^(3^2))
n é inteiro vale -p + 1             # -511
ok é logico vale ~(q > m) /\ (r ~= 0 \/ "a" = "b")   # (~(3>1)) /\ (verdade \/ mentira) = mentira
```

### B.3 Item III: funções nativas

Todas são chamadas como qualquer receita: `nome[args]` (a forma de chamada está no item IV).

| Nativa | Assinatura | Comportamento |
|---|---|---|
| `mostre[a, b, ...]` | básicos → nada | imprime os valores colados e **pula linha**. `mostre[]` só pula linha |
| `exiba[a, b, ...]` | básicos → nada | igual a `mostre`, mas **não** pula linha |
| `pegue_inteiro[]` | → inteiro | lê um inteiro da entrada padrão, ignorando espaços e quebras antes do valor. Se a entrada acabar, devolve 0 |
| `pegue_real[]` | → real | lê um real; aceita `7` e `7.5`. Se a entrada acabar, devolve 0.0 |
| `pegue_texto[]` | → texto | lê **uma palavra** (até 255 caracteres, sem espaços). Se a entrada acabar, devolve `""` |
| `tamanho[v]` | fileira → inteiro | número de posições (constante de compilação) |
| `comprimento[t]` | texto → inteiro | número de bytes |
| `raiz[x]` | número → real | raiz quadrada |
| `absoluto[x]` | inteiro → inteiro, real → real | valor absoluto |
| `inteiro_de[x]` | real → inteiro | descarta a parte decimal |

**Formato da impressão:** inteiro `%d`; real **sempre com 2 casas** (`%.2f`); texto como está; logico como `verdade` ou `mentira`.

```
exiba["Digite n, x e um nome: "]
n é inteiro vale pegue_inteiro[]
x é real vale pegue_real[]
nome é texto vale pegue_texto[]
mostre["Ola, ", nome, "! n = ", n, ", raiz de x = ", raiz[x]]
mostre[tamanho[notas], " ", comprimento[nome], " ", absoluto[-3], " ", inteiro_de[3.9]]
mostre["positivo? ", x > 0]          # positivo? verdade
```

### B.4 Item IV: sentenças

| Sentença | Forma |
|---|---|
| Atribuição | `ALVO recebe EXPR` |
| Condicional | `quando C << ... >> [contrario quando C << ... >>]* [contrario << ... >>]`. O `contrario` pode vir na linha do `>>` ou na seguinte |
| Repetição condicional | `durante C << ... >>` |
| Repetição contada | `conte VAR em INICIO..FIM [pulando P] << ... >>` |
| Chamada | `nome[args]`, como sentença (o retorno é descartado) ou dentro de expressão |

Regras do `conte`:
- A faixa é **inclusiva**.
- `VAR` é declarada automaticamente como inteiro, vale só no bloco e é **somente leitura**.
- `INICIO` e `FIM` são avaliados uma vez.
- `P` é um literal inteiro diferente de 0, com `-` opcional. O padrão é 1.
- Se a faixa estiver vazia, o corpo roda zero vezes.

```
x é inteiro vale 0
x recebe x + 10
quando x > 5 <<
    mostre["grande"]
>> contrario quando x = 5 <<
    mostre["igual"]
>> contrario <<
    mostre["pequeno"]
>>
k é inteiro vale 1
durante k <= 3 <<
    exiba[k, " "]                    # 1 2 3
    k recebe k + 1
>>
mostre[]
conte i em 10..1 pulando -3 <<
    exiba[i, " "]                    # 10 7 4 1
>>
mostre[]
relatorio[]                          # chamada como sentença
```

### B.5 Item V: funções, variáveis locais e globais, constantes

**Declaração:** `receita NOME [usa p1 é T1, p2 é T2, ...] [dá TIPO_BÁSICO] << corpo >>`

Retorno: `devolva EXPR` (receita com `dá`) ou `devolva` sozinho (receita sem `dá`, que é um procedimento).

- **Passagem:** tipos básicos passam por valor. **Fileira e ficha passam por referência.** O tamanho da fileira do argumento precisa ser **igual** ao do parâmetro.
- **Retorno:** só de tipo básico. Receita com `dá` precisa de pelo menos um `devolva`; o gerador ainda acrescenta um retorno padrão no fim.
- **Ordem e recursão:** recursão é permitida. Uma receita pode ser chamada antes da linha em que é declarada, porque há duas passadas, como na T07. Receitas só no nível global.
- **Global:** declaração no nível do arquivo, fora de qualquer `<< >>`. Vale do ponto da declaração em diante, inclusive dentro das receitas declaradas **depois** dela no texto.
- **Local:** declaração dentro de um `<< >>`. Vale naquele bloco e nos blocos internos. Parâmetros são locais. Um nome local pode esconder um global; redeclarar no mesmo bloco é erro.
- **Constante:** `NOME é TIPO_BÁSICO fixo em LITERAL`, global ou local. O literal pode ter `-`. Atribuir a uma constante é erro semântico.
- **Programa principal:** são as sentenças do nível global, executadas em ordem. Não existe `main` explícito.

```
TAXA é real fixo em 0.10                 # constante global
total_desconto é real vale 0             # variável global

ficha Produto <<
    nome é texto
    preco é real
>>

receita aplica_desconto usa p é Produto dá real <<     # ficha por referência
    LIMITE é real fixo em 50.0                         # constante local
    desconto é real vale p:preco * TAXA                # variável local
    quando desconto > LIMITE << desconto recebe LIMITE >>
    total_desconto recebe total_desconto + desconto    # altera a global
    devolva p:preco - desconto
>>

receita media usa v é fileira de 5 real dá real <<     # fileira por referência
    soma é real vale 0
    conte i em 1..tamanho[v] <<
        soma recebe soma + v@i
    >>
    devolva soma / tamanho[v]
>>

receita relatorio <<                                   # procedimento: sem parâmetros e sem retorno
    mostre["Desconto acumulado: ", total_desconto]
>>

receita fatorial usa n é inteiro dá inteiro <<         # recursiva
    quando n <= 1 << devolva 1 >>
    devolva n * fatorial[n - 1]
>>

item é Produto
item:nome recebe "Monitor"
item:preco recebe 900.0
mostre[item:nome, " sai por ", aplica_desconto[item]]  # Monitor sai por 850.00
relatorio[]                                            # Desconto acumulado: 50.00
mostre["5! = ", fatorial[5]]                           # 5! = 120
```

### B.6 Gramática ANTLR 4 de referência

**`QuipoLexer.g4`**

```antlr
lexer grammar QuipoLexer;
T_INTEIRO:'inteiro'; T_REAL:'real'; T_TEXTO:'texto'; T_LOGICO:'logico'|'lógico';
FILEIRA:'fileira'; FICHA:'ficha';
EH:'é'|'eh'|'e'; VALE:'vale'; FIXO:'fixo'; EM:'em'; DE:'de'; RECEBE:'recebe';
QUANDO:'quando'; CONTRARIO:'contrario'|'contrário'; DURANTE:'durante';
CONTE:'conte'; PULANDO:'pulando';
RECEITA:'receita'; USA:'usa'; DA:'dá'|'da'; DEVOLVA:'devolva';
VERDADE:'verdade'; MENTIRA:'mentira'; QUOCIENTE:'quociente'; RESTO:'resto';

HABITO : '==' | '!=' | '&&' | '||' | '!' | '{' | '}' | ';' | ':=' | '%' ;  // erro léxico com dica

ABRE:'<<'; FECHA:'>>'; FAIXA:'..';
DIF:'~='; NAO:'~'; E_LOG:'/\\'; OU_LOG:'\\/';
MENORIG:'<='; MAIORIG:'>='; MENOR:'<'; MAIOR:'>'; IGUAL:'=';
MAIS:'+'; MENOS:'-'; VEZES:'*'; BARRA:'/'; POT:'^';
ACOL:'['; FCOL:']'; APAR:'('; FPAR:')'; VIRG:','; ARROBA:'@'; DOISP:':';

REAL_LIT     : [0-9]+ '.' [0-9]+ ;
INT_LIT      : [0-9]+ ;                       // "1..10" -> INT FAIXA INT
TEXTO_LIT    : '"' ( '\\' . | ~["\\\r\n] )* '"' ;   // escapes validados no Python (erro léxico)
TEXTO_ABERTO : '"' ( '\\' . | ~["\\\r\n] )* ;       // erro léxico: texto não fechado
ID           : [\p{L}_] [\p{L}\p{Nd}_]* ;
COMENTARIO   : '#' ~[\n]* -> skip ;
NL           : '\n' ;
ESPACO       : [ \t]+ -> skip ;
ERRO         : . ;                            // erro léxico: símbolo inválido
```

**`QuipoParser.g4`**

```antlr
parser grammar QuipoParser;
options { tokenVocab = QuipoLexer; }

programa    : NL* ( item ( NL+ item )* )? NL* EOF ;
item        : declFicha | declReceita | sentenca ;
declFicha   : FICHA ID ABRE NL* campo ( NL+ campo )* NL* FECHA ;
campo       : ID EH tipo ;
declReceita : RECEITA ID ( USA param ( VIRG param )* )? ( DA tipoBasico )? bloco ;
param       : ID EH tipo ;
bloco       : ABRE NL* ( sentenca ( NL+ sentenca )* )? NL* FECHA ;

sentenca    : declaracao | atribuicao | chamada | condicional | durante | conte | retorno ;
declaracao  : ID EH tipo ( VALE expr | FIXO EM literal )? ;   // fixo: tipo básico (semântico)
literal     : MENOS? ( INT_LIT | REAL_LIT ) | TEXTO_LIT | VERDADE | MENTIRA ;
tipo        : tipoBasico | FILEIRA DE tamanho tipoElem | ID ;
tipoElem    : tipoBasico | ID ;
tamanho     : INT_LIT | ID ;
tipoBasico  : T_INTEIRO | T_REAL | T_TEXTO | T_LOGICO ;

atribuicao  : alvo RECEBE expr ;
alvo        : ID seletor* ;
seletor     : ARROBA indice | DOISP ID ;
indice      : INT_LIT | ID | APAR expr FPAR ;
condicional : QUANDO expr bloco ( NL* CONTRARIO ( condicional | bloco ) )? ;
durante     : DURANTE expr bloco ;
conte       : CONTE ID EM expr FAIXA expr ( PULANDO MENOS? INT_LIT )? bloco ;
retorno     : DEVOLVA expr? ;
chamada     : ID ACOL ( expr ( VIRG expr )* )? FCOL ;

expr        : ou ;
ou          : e ( OU_LOG e )* ;
e           : nao ( E_LOG nao )* ;
nao         : NAO nao | igualdade ;
igualdade   : relacional ( ( IGUAL | DIF ) relacional )? ;               // ? = não associativo
relacional  : aditiva ( ( MENOR | MENORIG | MAIOR | MAIORIG ) aditiva )? ;
aditiva     : mult ( ( MAIS | MENOS ) mult )* ;
mult        : unaria ( ( VEZES | BARRA | QUOCIENTE | RESTO ) unaria )* ;
unaria      : MENOS unaria | potencia ;
potencia    : posfixa ( POT unaria )? ;                                 // direita; -2^2 = -(2^2)
posfixa     : primaria seletor* ;
primaria    : INT_LIT | REAL_LIT | TEXTO_LIT | VERDADE | MENTIRA | chamada | ID | APAR expr FPAR ;
```

Por que a gramática não tem ambiguidade:
- Toda sentença começa por palavra-chave, exceto três que começam por `ID`: `ID é`, `ID recebe/@/:` e `ID [`. O segundo token já decide (LL(2)).
- O `<<` termina a expressão de `quando`, `durante` e `conte`, e o `..` termina o início da faixa.
- O `contrario` depois de quebras de linha é resolvido pelo ALL(*), porque `contrario` nunca começa uma sentença.

### B.7 Regras semânticas (item 3.2a)

Visitor em duas passadas, tabelas encadeadas por bloco e tipo `erro` para não gerar cascata.

1. Usar só depois de declarar. Não redeclarar no mesmo bloco. Um bloco interno pode esconder um nome externo.
2. Nomes de nativas e palavras-chave não podem ser declarados.
3. Atribuição, inicialização, argumento e `devolva` exigem tipos compatíveis. A única promoção é de inteiro para real.
4. Condições de `quando` e `durante` precisam ser `logico`. Os limites de `conte` precisam ser inteiros, e o `pulando` diferente de 0.
5. `@` só em fileira, com índice inteiro. `:` só em ficha, com campo existente.
6. Constantes: tipo básico, literal compatível, e não podem ser alvo de `recebe`. A variável de `conte` também não pode ser alvo.
7. Chamadas: a receita precisa existir; o número e os tipos dos argumentos precisam conferir; o tamanho da fileira e o nome da ficha precisam ser exatos. Procedimento (sem `dá`) não pode ser usado dentro de expressão. `mostre` e `exiba` aceitam zero ou mais argumentos de tipo básico.
8. `devolva` só dentro de receita, com valor se e somente se a receita tem `dá`. Receita com `dá` precisa ter pelo menos um `devolva`.
9. Ficha e receita só no nível global. Campos e parâmetros não podem se repetir.
10. Não se atribui fileira ou ficha inteira. Fileira e ficha não podem ser operando nem argumento de `mostre`.
11. `quociente` e `resto` só com inteiros. `~`, `/\` e `\/` só com logico. Texto só com operadores de comparação.
12. Uma receita só enxerga globais declaradas antes dela no texto.
13. Dicas para erros comuns de LLM:
    - `v[i]` com `v` sendo fileira: "use v@i".
    - `print`, `if`, `while`, `for`, `return`, `se`, `enquanto`, `para`, `leia`, `escreva`, `and`, `or`, `not`, `nao`, `ou`, `true`, `false`, `verdadeiro`, `falso`, `int`, `float`, `string` usados como nome: "não declarada; em Quipo use ...".

---

## (C) Os 3 algoritmos na Quipo

**Média de 10 números**

```
soma é real vale 0
conte i em 1..10 <<
    soma recebe soma + pegue_real[]
>>
mostre["Media: ", soma / 10]
```

Com a entrada `1 2 3 4 5 6 7 8 9 10`, a saída é `Media: 5.50`.

**Maior dentre 20 números**

```
maior é real vale pegue_real[]
conte i em 2..20 <<
    x é real vale pegue_real[]
    quando x > maior <<
        maior recebe x
    >>
>>
mostre["Maior: ", maior]
```

**15 termos de Fibonacci** (um termo por linha, de 0 a 377)

```
a é inteiro vale 0
b é inteiro vale 1
conte i em 1..15 <<
    mostre[a]
    proximo é inteiro vale a + b
    a recebe b
    b recebe proximo
>>
```

**Variante com tipos derivados**, para os exemplos avançados do item 3.2f:

```
QTD é inteiro fixo em 20
receita maior_de usa v é fileira de 20 real dá real <<
    m é real vale v@1
    conte i em 2..tamanho[v] <<
        quando v@i > m << m recebe v@i >>
    >>
    devolva m
>>
nums é fileira de QTD real
conte i em 1..QTD << nums@i recebe pegue_real[] >>
mostre["Maior: ", maior_de[nums]]
```

Atenção: **não coloquem estes três programas literalmente na especificação** que a LLM vai ler. Usem variações (soma de N valores, menor de N, tabuada, contagem de pares), para a aplicação continuar legítima.

---

## (D) Auditoria de originalidade

| Item | Construções | Lembra | Linguagem "ocupada" |
|---|---|---|---|
| **I** Tipos | `x é T vale v`, `fileira de N T`, `ficha N << >>`, `v@i`, `p:campo`, `verdade`/`mentira` | Os nomes `inteiro`, `real` e `texto` vêm do próprio enunciado, e `logico` coincide com o nome usado no Portugol. A forma "X é T" lembra de longe o Inform 7. Ninguém indexa com `@`, acessa campo com `:` nem usa `verdade`/`mentira` | Portugol (só nomes de tipo) |
| **II** Operadores | `+ - * /` (`/` sempre real), `^`, `~=`, `~`, `/\`, `\/`, `quociente`, `resto`, `=` só como comparação | `^`, `~=` e `~` são do MATLAB/Lua, e o MATLAB também faz `/` real. `/\` e `\/` são notação de lógica matemática (TLA+). `quociente` e `resto` em palavra são próprios | MATLAB/Lua, TLA+ |
| **III** Nativas | `mostre`, `exiba`, `pegue_inteiro`/`real`/`texto`, `tamanho`, `comprimento`, `raiz`, `absoluto`, `inteiro_de`; impressão com vários argumentos; leitura que devolve valor | Nenhuma: não é `print`/`printf`/`writeln`/`leia`/`escreva`/`input`/`DISPLAY`. O item define só nomes e comportamento; a forma de chamar pertence ao IV | — |
| **IV** Sentenças | `x recebe e`, `quando … << >> contrario << >>`, `durante c << >>`, `conte i em a..b pulando p`, `f[args]` | A faixa inclusiva `a..b` lembra Kotlin/Ruby. A chamada `f[x]` lembra a Wolfram Language (Mathematica). `recebe`, `quando/contrario`, `durante` e `pulando` são próprios | Kotlin/Ruby, Wolfram |
| **V** Funções | `receita f usa p é T dá T << devolva x >>`, `fixo em`, global pela posição no arquivo, local pelo bloco | Nenhuma: não tem `def`/`function`/`func`, nem parênteses na declaração, nem `return`/`retorne` | — |

**Conferência cruzada:**

| Linguagem | Onde aparece | O que a Quipo evita para não repetir |
|---|---|---|
| Portugol | só no I | `se/entao/senao/fimse`, `enquanto`, `para…de…ate…passo`, `repita`, `e/ou/nao`, `leia/escreva`, `funcao/retorne`, `verdadeiro/falso`, `<-` |
| MATLAB/Lua | só no II | `end`, `function`, `local`, `if…then`, comentário `%` ou `--` |
| TLA+ | só no II | — |
| Kotlin/Ruby | só no IV | `fun`, `val`, `def`, `when…->` |
| Wolfram | IV | — |

Nenhuma linguagem conhecida aparece em dois itens. Três riscos residuais, com a defesa e o plano B de cada um:

1. **Chamada `f[x]` também nas nativas (III).** É a mesma construção da linguagem, que ela usa de forma uniforme, e está definida só no item IV. A Wolfram não é linguagem clássica. Mesmo assim, perguntar ao professor (G2). Se ele contar como repetição, não há troca barata que resolva, porque qualquer forma de chamada aparece nos dois itens. Defender.
2. **Escolhas globais:** quebra de linha como terminador (Python/BASIC) e comentário `#`. Não pertencem a nenhum item e devem ser apresentadas na seção "Decisões léxicas", fora de I a V.
3. **`logico`:** se o professor considerar Portugol, ele só aparece no I. Plano B: trocar por `booleano`, que muda um token.

---

## (E) Decisões arquiteturais fundacionais (não mudar depois)

1. **Linha de comando:** `./quipo [-o nome] < prog.qpo`, um script que chama `python3 quipo.py`.
   - O compilador lê **toda a stdin**: `sys.stdin.buffer.read().decode("utf-8-sig")`, troca `\r\n` e `\r` por `\n`, aplica `unicodedata.normalize("NFC", ...)` e passa o texto para `InputStream`.
   - O fonte nunca vem de argumento.
2. **Fases e saída de erro:** léxico → verificação de `v@i` colado → sintático → semântico → geração de IR → clang.
   - Todos os erros vão para a **stdout**, no formato fixo e em ASCII: `Erro lexico na linha N: ...`, `Erro sintatico na linha N: ...`, `Erro semantico na linha N: ...`.
   - **Léxico:** a varredura procura tokens `ERRO`, `TEXTO_ABERTO`, `HABITO` e escapes inválidos, e informa **todos**.
   - **Sintático:** só **o primeiro**, com um `ErrorListener` próprio que substitui o padrão (o padrão escreve em stderr). Quando falta um token, a linha informada é a do token anterior.
   - **Semântico:** informa **todos**.
   - Havendo qualquer erro, o compilador sai com código 1, sem IR e sem executável.
3. **IR × saída do programa:** o compilador **nunca executa o programa**.
   - Sem erro: grava `programa.ll`, roda `clang -Wno-override-module programa.ll -o programa` e, se o clang terminar bem, **imprime a IR na stdout** e sai com 0.
   - Se o clang falhar: `Erro interno: ...` na stdout e código 2.
   - O programa roda com outro comando: `./programa < entrada.txt`. Assim a IR nunca se mistura com a saída dele, e a stdin de cada processo é separada.
4. **Tipos no LLVM:** inteiro `i32`; real `double`; logico `i1`; texto `ptr` (texto nulo vale `""`); `fileira de N T` como `[N x T]`; ficha como `%ficha.Nome = type {...}`.
   - Fileira e ficha passadas como parâmetro viram `ptr`.
   - **Só ponteiros opacos (`ptr`).** Nunca emitir `i8*`.
5. **Conversões:** `sitofp` em todo ponto onde um inteiro vira real, centralizado numa função `converte(valor, de, para)`.
   - `/` converte os dois lados e usa `fdiv`. `quociente` e `resto` usam `sdiv`/`srem`, com teste de zero.
   - `inteiro_de` usa `fptosi`.
   - Literais reais saem em hexadecimal, exatos: `struct.pack('<d', v)` e depois `0x%016X`.
6. **Texto:**
   - Cada literal vira `@.str.N = private unnamed_addr constant [L x i8] c"...\00"`, com L = bytes UTF-8 + 1. Todo byte fora do ASCII imprimível sai como `\XX`.
   - Impressão sempre com `printf("%s", s)`.
   - `=`, `~=` e as ordens usam `strcmp`.
   - Uma função do prelúdio, `@__qp_txt`, troca o ponteiro nulo por `""`. Isso permite usar `zeroinitializer` em tudo.
   - `pegue_texto` faz `malloc(256)` + `scanf(" %255s")` a cada chamada. Não há `free`.
7. **Memória:**
   - Globais: `@g.<nome>.<n> = global <T> zeroinitializer`. O `vale` vira um `store` executado no `@main`, no ponto da linha.
   - Locais: **toda `alloca` vai no bloco de entrada da função**, inclusive as de blocos internos e a variável do `conte`. O `vale` vira `store` no lugar da declaração.
   - Os nomes na IR são o ASCII do nome mais um contador. Nunca acento.
8. **Escopo e constantes:** tabelas encadeadas, uma por bloco `<< >>`, por receita e pelo `conte`. As constantes são dobradas: o literal é colocado direto onde a constante é usada.
9. **Laços:**
   - `durante`: blocos `cond` → `corpo` → `cond`.
   - `conte`: início e fim avaliados uma vez e guardados em `alloca` ocultas. Como o passo é literal, a comparação é fixa na compilação (`icmp sle` se o passo é positivo, `sge` se é negativo), e o incremento usa `add`.
10. **Curto-circuito:** `/\` e `\/` guardam o resultado num `alloca i1` temporário e usam `br`. Sem `phi`.
11. **Erros de execução:** uma função do prelúdio, `@__qp_erro(i32 linha, i32 codigo, i32 a, i32 b)`, imprime na stdout, por exemplo `Erro de execucao na linha 7: indice 0 fora de 1..10`, e chama `exit(1)`.
   - Casos cobertos: índice fora da faixa (verificado com `icmp ult` sobre `i-1`, que também pega índice negativo), `quociente` ou `resto` por 0, e potência inteira com expoente negativo.
12. **Prelúdio em IR**, emitido em todo módulo, chamando só a libc e intrínsecos:
    - leitura e impressão;
    - `@__qp_pot_i32`, `@__qp_txt`, `@__qp_erro`;
    - `declare` de `printf`, `scanf`, `malloc`, `strcmp`, `strlen`, `exit`, `@llvm.sqrt.f64` e `@llvm.fabs.f64`.
    - Sem runtime em C (depende de G4).
13. **Estrutura do código-fonte e do programa gerado:**
    - O programa principal é `define i32 @main()`, com as sentenças globais em ordem e `ret i32 0` no fim.
    - Depois de um `devolva`, abrir um rótulo `morto.N` para o código que vier depois.
    - Toda receita termina com um `ret` padrão.
    - Pastas: `gramatica/`, `gerado/` (o parser gerado vai no ZIP) e `exemplos/{iniciante,intermediario,avancado}/{ok,erro}`.
    - Cada exemplo tem `.qpo`, `.in` (se precisar) e `.esperado`. Um `testes.sh` compara tudo.
14. **O que reaproveitar da T07:**
    - Arquitetura: ANTLR com alvo Python, Visitor, duas passadas, tabelas encadeadas e tipo `erro`.
    - Prioridade das palavras-chave sobre `ID`, `NL` como separador, comentário `#` e escada de precedência.
    - Vetores (GEP), registros (struct + GEP), funções, aridade e `print` pré-declarado.
    - Geração do `if` com `br` e rótulos.
    - **Antes:** trocar os `#` das linhas 44 do lexer e 45 do parser por `//`, recuperar o código Python da T07 **hoje** e confirmar que o gerador usa `ptr`.
15. **Ferramentas:** ANTLR jar e `antlr4-python3-runtime` na **mesma versão** (por exemplo 4.13.2). Hoje nenhum dos dois está instalado.

---

## (F) Decisões em aberto

| # | Decisão | Opções | Recomendação |
|---|---|---|---|
| F1 | Operadores lógicos | (a) `/\ \/ ~`; (b) `& \| ~`, que mantém o item II todo "MATLAB" e é mais fácil para a LLM; (c) palavras `e/ou/nao`, que reintroduzem o Portugol | **(a)**. Trocar para (b) só se o piloto de 29/11 mostrar erro repetido |
| F2 | Forma da chamada | (a) `f[x]`; (b) `f(x)`, que é C/Python | **(a)**, com a dica "chamada usa colchetes" no `ErrorListener`. Trocar só se o piloto falhar |
| F3 | Laço contado | (a) `conte i em 1..10`; (b) `conte i de 1 ate 10`, que espelha o `para` do Portugol | **(a)**, repetindo "inclusivo" e o exemplo `1..10` no documento |
| F4 | Nome do tipo lógico | (a) `logico`; (b) `booleano` | **(a)**. (b) fica como plano B se o professor apontar Portugol |
| F5 | `pegue_texto` | (a) uma palavra (`%255s`); (b) o resto da linha (`" %255[^\n]"`) | **(a)**: toda leitura é por token, um modelo mental só |
| F6 | Matriz (fileira de fileira) | (a) não; (b) sim | **(a)**. Promete menos e testa menos |
| F7 | Quantos erros informar | (a) léxico: todos, sintático: o primeiro, semântico: todos; (b) só o primeiro em tudo | **(a)**: a LLM corrige mais coisas por rodada |
| F8 | Erro de execução | (a) stdout e código 1; (b) stderr | **(a)**: aparece no print da tela da aplicação |
| F9 | `^` com expoente inteiro negativo | (a) erro de execução; (b) devolve 0; (c) `^` sempre dá real | **(a)** |
| F10 | Executável | (a) `./programa` com opção `-o nome`; (b) `a.out` | **(a)** |
| F11 | Ordem entre textos | (a) todos os relacionais via `strcmp`; (b) só `=` e `~=` | **(a)**: o custo extra é uma instrução `icmp` |
| F12 | `e` como grafia de `é` | (a) aceitar; (b) só `é`/`eh` | **(a)**: `e` não é operador na Quipo |
| F13 | Divisão do trabalho | — | Membro A: gramáticas, listeners e semântico. Membro B: gerador, prelúdio, clang e testes. **Os dois** precisam saber explicar tudo, porque quem faltar perde metade da nota daquela apresentação |

---

## (G) Perguntas ao professor ou monitor (antes de 30/11)

1. A especificação é apresentada quando: em aula antes do dia 30, ou junto com o desenvolvimento em 01 ou 03/12?
2. Sobre a penalidade de 0,2:
   - Ela conta por linguagem conhecida repetida em itens diferentes?
   - `+ - * / < >` contam como sintaxe de linguagem ou como notação matemática?
   - A mesma forma de chamada (`f[x]`) usada nas nativas (III) e nas sentenças (IV) conta como repetição?
   - Nomes de tipo em português (`inteiro`, `real`, `logico`) contam como Portugol?
3. O fluxo em dois comandos atende o item 3.2c? Primeiro `./quipo < prog.qpo`, que imprime a IR e gera `./programa`; depois `./programa < entrada.txt`.
4. Podemos emitir um prelúdio de funções auxiliares em LLVM IR junto com cada programa, chamando só a libc? Ou podemos ligar com um runtime em C?
5. Sobre os erros: basta o primeiro erro sintático? Listar vários erros semânticos é aceito? O formato da mensagem é livre, desde que tenha o tipo e a linha?
6. O compilador pode ser escrito em Python com ANTLR?
7. Sobre a aplicação:
   - A conta 3 × 1,0 dá mais que os 2,0 da etapa. Como fica?
   - O que conta como "erro de compilação": cada tentativa?
   - Podemos devolver a mensagem de erro para a LLM corrigir?
   - Há uma LLM obrigatória? É ao vivo, ou vale apresentar com logs?
   - O prompt pode ser a especificação inteira?
8. Podemos apresentar o desenvolvimento em 03/12?
9. Existe formato de saída exigido nos algoritmos? Por exemplo, a média com 2 casas.
10. O cabeçalho diz "2025.2, Versão 1". Vai sair outra versão do enunciado?

---

## (H) Riscos e o que fica de fora

**Riscos e mitigação:**

| Risco | Mitigação |
|---|---|
| O código Python da T07 não está no disco | Recuperar hoje. Se não der, o gerador começa do zero, e a arquitetura em (E) já está definida para isso |
| ANTLR não instalado | Instalar hoje o jar e o runtime na mesma versão. Validar uma gramática mínima antes de seguir |
| Tamanho dos literais de texto em bytes (bug já confirmado aqui) | Gerar o literal por função, nunca à mão. Ter um teste com `"Média"` |
| A LLM erra a sintaxe | Piloto em 29/11. A especificação traz uma "cola" do tipo "NÃO escreva X, escreva Y" (`x = 5` → `x recebe 5`; `print(...)` → `mostre[...]`; `v[i]` → `v@i`; `&&` → `/\`; `{ }` → `<< >>`; `for` → `conte i em 1..n`; `while` → `durante`; `else` → `contrario`). Mensagens de erro com dica |
| `v@i-1` com o sentido errado | Erro sintático pela verificação de tokens colados. Exemplos sempre com `v@(i-1)` |
| Promessa maior que os testes | Tudo o que estiver na especificação precisa ter exemplo de **acerto e de erro**. Na dúvida, cortar da especificação **antes** de 30/11 |
| `alloca` dentro de laço, bloco depois de `ret`, `printf` variádico | Regras de (E7), (E13) e assinatura `call i32 (ptr, ...)` |
| Ausência na apresentação | Os dois presentes nas duas datas, cada um sabendo explicar todo o compilador |
| A LLM se comporta diferente ao vivo | Logs e prints das rodadas guardados como plano B |

**Fora do escopo (não prometer na especificação):**
- classes e métodos;
- concatenação, indexação e leitura de linha de texto;
- matriz, ficha dentro de ficha, retorno de fileira ou ficha, atribuição de fileira ou ficha inteira;
- vetor dinâmico;
- `parar`/`continuar`, escolha/caso;
- várias variáveis por linha, `+=`/`++`;
- receitas aninhadas, sobrecarga, receitas variádicas do usuário;
- formatação configurável de real;
- `free`.

**Corte de emergência**, se o tempo apertar, nesta ordem (nenhum item é necessário para os 3 algoritmos):
1. ordem `<`/`>` entre textos;
2. `^` inteiro;
3. fileira de ficha;
4. verificação de expoente negativo.

---

## (I) Cronograma

| Data | Entregas |
|---|---|
| **Sáb 28/11** | Recuperar a T07. Instalar o ANTLR (jar + runtime). Corrigir os `#` nas gramáticas. Fechar F1 a F13. Mandar as perguntas G1 a G10. Escrever os `.g4` da seção B.6 e gerar o parser |
| **Dom 29/11** | Escrever a especificação: itens I a V com exemplos, tabela de precedência, EBNF, auditoria (D), cola e 3 a 5 programas que sejam **variações** dos algoritmos. **Validar todos os exemplos no parser.** **Piloto com LLM:** colar a especificação e pedir média, maior e Fibonacci (em mais de uma LLM, se possível). Ajustar F1, F2 e F3 se houver erro repetido |
| **Seg 30/11** | Revisão final. **Submeter no SIGAA até 23:59.** Começar o driver: leitura da stdin, NFC, listeners na stdout, varredura léxica e verificação do `v@i` colado |
| **Ter 01/12** | Semântico completo (B.7). Se a apresentação for obrigatória neste dia: front-end, IR das expressões e prints |
| **Qua 02/12** | Gerador: prelúdio, tipos, expressões, curto-circuito, `quando`/`durante`/`conte`, globais e locais, fileira, ficha, receitas com passagem por referência, verificações de execução, clang e impressão da IR |
| **Qui 03/12** | Manhã: exemplos d/e/f, cada um com acerto e com erro léxico, sintático e semântico, cobrindo **todos** os operadores e tipos; `testes.sh`; README (instalação de Python, runtime ANTLR, Xcode CLT e Java só para regenerar; execução com exemplos de erro e de acerto). **Apresentação** |
| **Sex 04/12** | Corrigir o que for apontado. Montar o ZIP: fonte, `.g4`, `gerado/`, README, exemplos e scripts. **Submeter até 23:59** |
| **Sáb 05 a Seg 07/12** | Aplicação: prompt de ensino a partir da especificação; rodar os 3 algoritmos várias vezes; corrigir bugs do compilador (não mudar a linguagem); preparar entradas e saídas esperadas; rascunhar o PDF |
| **Ter 08 ou Qui 10/12** | **Apresentação da aplicação**, com os dois membros presentes e os logs como plano B |
| **Sex 11/12** | PDF final com prompts, código gerado, comando de compilação, comando de execução, entrada, saída e cada rodada de correção. **Submeter até 23:59** |
