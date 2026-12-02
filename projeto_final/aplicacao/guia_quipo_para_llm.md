# Guia da Quipo para LLM

Este guia basta para escrever programas Quipo que compilam de primeira. Ele resume a especificação oficial
(`Especificacao_Quipo.pdf`, 28 páginas, de 30/11/2026; quando os dois parecerem divergir, vale a especificação).
Todo bloco ` ```quipo ` aqui foi compilado com o compilador real e, quando vem seguido de **Entrada** e **Saída**,
executado com essa entrada e conferido. Blocos ` ```text ` mostram entrada, saída ou código **errado**.

## 1. Regras de ouro

1. Quipo é uma linguagem em português para processamento de dados. Não existe `main`: as sentenças do arquivo rodam de cima para baixo.
2. **Uma sentença por linha.** Não existe `;`, e nada continua na linha seguinte (nem chamada longa, nem cabeçalho de receita).
3. Blocos usam `<<` e `>>`. Ponha o `<<` **na linha do cabeçalho** (`quando x > 0 <<`; a linha seguinte também é aceita). Um bloco de uma linha só cabe **uma** sentença: `quando x > 0 << mostre[x] >>`.
4. Declare com `nome é TIPO vale VALOR`, **uma variável por linha**. Depois, mude o valor só com `recebe`. O `=` só compara e o diferente é `~=`.
5. **Toda chamada usa colchetes**, mesmo vazia: `mostre[x]`, `f[a, b]`, `pegue_inteiro[]`. Nunca use parênteses para chamar.
6. Posição de fileira: `v@i`, `v@3`, `v@(i + 1)`. Campo de ficha: `p:nome`. Nunca escreva `v[i]` nem `p.nome`.
7. Os operadores lógicos ficam entre pontos (`.e.`, `.ou.`, `.não.`) e os valores lógicos são `verdade` e `mentira`.
8. `/` sempre dá real. Para inteiros, use `quociente` e `resto` (não existe `%`). Real só vira inteiro com `inteiro_de[x]` (corta) ou `arredonde[x]`.
9. **Tudo é declarado antes de ser usado, inclusive as receitas.** Escreva as receitas no começo do arquivo, antes da primeira chamada. Uma receita só enxerga as globais declaradas **acima** dela.
10. **Parâmetro é só de leitura.** Para a receita alterar o que recebeu (variável, fileira, ficha), marque o parâmetro com `muda`. Para só mexer numa cópia, copie para uma local: `k é inteiro vale n`.
11. **Maiúsculas e acentos não contam nos nomes**: `N` e `n` são o mesmo nome, `média` e `media` também. Use nomes realmente diferentes (`QTD` e `n`).
12. Fileiras têm faixa fixa, conhecida na compilação: `fileira 1 até 10 de real`, ou `fileira 1 até N de real` com `N é inteiro fixo em 10`. Quando a quantidade vem da entrada, declare um máximo (`MAX`), conte quantos leu (`n`) e trabalhe com a **fatia** `v@(1 até n)`.
13. `mostre[a, b]` cola os valores **sem espaço**, então os espaços entram no texto: `mostre["Total: ", t]`. Real sai com 2 casas.
14. Acumuladores (soma, contador, maior) são declarados **antes** do laço; dentro dele, use `recebe`. Escrever `x é inteiro vale ...` de novo dentro de um bloco cria **outra** `x`, que some no `>>`.
15. Ler depois do fim da entrada **para o programa** (`entrada acabou`). Para ler "até acabar", teste `acabou[]` antes de cada leitura.
16. Faça exatamente o que a tarefa pede: só leia da entrada se ela mandar ler, só escreva o que ela pedir (nada de "Digite um número") e, se ela pedir uma receita, escreva a receita e use-a.

### Gabarito de programa

A ordem segura no arquivo é: constantes, tipos com faixa e fichas; as globais que as receitas usam; as receitas;
e por fim o programa principal.

```quipo
# ---------- 1. constantes, tipos com faixa e fichas ----------
QTD é inteiro fixo em 3
tipo Nota é real 0.0 até 10.0
ficha Aluno <<
    nome é texto
    nota é Nota
>>

# ---------- 2. globais que as receitas usam ----------
CORTE é real fixo em 7.0

# ---------- 3. receitas (sempre antes da primeira chamada) ----------
receita situacao usa n é Nota dá texto <<
    quando n >= CORTE << devolva "aprovado" >>
    devolva "reprovado"
>>

# ---------- 4. programa principal ----------
turma é fileira 1 até QTD de Aluno
conte i em 1 até QTD <<
    turma@i:nome recebe pegue_texto[]
    turma@i:nota recebe pegue_real[]
>>
conte i em 1 até QTD <<
    mostre[turma@i:nome, ": ", turma@i:nota com 1 casa, " (", situacao[turma@i:nota], ")"]
>>
```
Entrada:
```text
Ana 8.5
Bruno 6
Caio 9.5
```
Saída:
```text
Ana: 8.5 (aprovado)
Bruno: 6.0 (reprovado)
Caio: 9.5 (aprovado)
```

## 2. Referência rápida

### Declarações e tipos
```quipo
TAM é inteiro fixo em 5                    # constante: expressão estática (literais, constantes e contas)
ULTIMO é inteiro fixo em TAM - 1           # uma constante pode usar outra
tipo Nota é real 0.0 até 10.0              # tipo com faixa: SEM "de"; só no nível do arquivo
tipo Mes é inteiro 1 até 12
ficha Aluno <<                             # registro: só no nível do arquivo, um campo por linha
    nome é texto
    nota é Nota
    provas é fileira 1 até 3 de real
>>
idade é inteiro vale 20                    # inteiro (32 bits)
altura é real vale 1.75                    # real: dígitos dos dois lados do ponto
cidade é texto vale "Teresina"
ativo é lógico vale verdade                # lógico (ou logico)
contador é inteiro                         # sem vale: 0, 0.0, "", mentira ou o limite inferior da faixa
peso é real vale 70                        # inteiro vira real sozinho (70.00)
m é Mes                                    # começa em 1, o limite inferior
notas é fileira 1 até TAM de real          # posições 1 a 5, todas 0.0
horas é fileira 0 até ULTIMO de inteiro    # posições 0 a 4
turma é fileira 1 até 30 de Aluno          # fileira de fichas
a é Aluno
notas@1 recebe 9.5
notas@(contador + 2) recebe 7.0            # índice calculado vai entre parênteses
a:nome recebe "Caio"
a:provas@2 recebe 8.0
turma@3:nota recebe 6.5
turma@1 recebe a                           # ficha é copiada inteira com recebe
mostre[turma@1:nome, " ", soma_de[notas], " ", tamanho[horas], " ", m]
```
Saída:
```text
Caio 16.50 5 1
```
- `vale` e `fixo em` só servem para tipo básico ou tipo com faixa. Fileiras e fichas começam com o valor inicial de
  cada posição ou campo.
- **Fichas** podem ser copiadas inteiras (`a recebe b`); **fileiras não** (copie posição por posição). Nenhuma das duas
  é comparada nem mostrada inteira.
- Não há fileira de fileira nem ficha dentro de ficha. Um campo pode ser uma fileira (`provas` acima).
- **Expressão estática** é feita só de literais, constantes `fixo em`, operadores e parênteses. Ela é exigida nos
  limites de fileira e de tipo, em `fixo em`, em `pulando`, em `com N casas` e nos `sendo`. Uma variável (`vale`) não
  serve: `fileira 1 até n` é erro quando `n` é variável.
- Índice: `v@3`, `v@i`, `v@-3`, `v@-i` direto; qualquer outra coisa entre parênteses (`v@(i + 1)`, `v@(n - i)`,
  `v@(primeiro_indice[v])`).
  O índice é inteiro. Índice fora da faixa para o programa com erro.
- Tipo com faixa: todo valor guardado é conferido. Se for estático e estiver fora, é erro de compilação; senão, o
  programa para com `valor 11.0 fora da faixa 0.0 até 10.0 do tipo 'Nota'`. Nas contas, vale como o tipo-base.
- Texto não tem índice nem concatenação. Com texto só há `=`, `~=`, `<`... (ordem dos bytes), `tamanho[s]` e `mostre`.

### Fatia: um trecho da fileira
`v@(A até B)` é o trecho de `A` até `B`, com os mesmos índices e sem cópia. Ela só aparece como argumento: de uma
nativa que recebe fileira ou de um parâmetro `fileira de T` (sem faixa). É assim que se trabalha só com a parte lida.
```quipo
v é fileira 1 até 6 de inteiro
conte i em 1 até 6 << v@i recebe i * 10 >>
n é inteiro vale 3
mostre[soma_de[v@(1 até n)], " ", media_de[v@(2 até 4)], " ", tamanho[v@(1 até n)]]
```
Saída:
```text
60 30.00 3
```
A fatia `v@(1 até 0)` é vazia (`soma_de` dá 0; `media_de`, `maior_de` e `menor_de` param o programa com `fileira vazia`).

### Operadores (do mais forte para o mais fraco)
| Nível | Operadores | Observação |
|---|---|---|
| 1 | `( )`, `f[..]`, `v@i`, `p:c` | |
| 2 | `^` | à direita: `2 ^ 3 ^ 2` = 512; inteiro ^ inteiro dá inteiro (expoente inteiro negativo para o programa: escreva `2.0 ^ -1`) |
| 3 | `-` unário | `-2 ^ 2` = -4 |
| 4 | `*` `/` `quociente` `resto` | `/` sempre dá real; `quociente` e `resto` só com inteiros; `-7 quociente 2` = -3, `-7 resto 2` = -1 |
| 5 | `+` `-` | só números (não há concatenação de texto) |
| 6 | `<` `<=` `>` `>=` | número com número ou texto com texto; lógico não se ordena; **não encadeia** (`a < b < c` é erro) |
| 7 | `=` `~=` | mesmo tipo básico (inteiro com real vale); não encadeia |
| 8 | `.não.` (ou `.nao.`) | pega a comparação inteira: `.não. a > b` é `.não. (a > b)`; depois de `=`, `<` etc. exige parênteses: `a = (.não. b)` |
| 9 | `.e.` | curto-circuito |
| 10 | `.ou.` | curto-circuito |

```quipo
mostre[7 / 2, " ", 7 quociente 2, " ", 7 resto 2, " ", -7 quociente 2, " ", -7 resto 2]
mostre[2 ^ 3 ^ 2, " ", -2 ^ 2, " ", 2.0 ^ -1, " ", (1 + 2) * 1.5]
x é inteiro vale 4
mostre[x resto 2 = 0, " ", x ~= 4, " ", .não. x > 3, " ", x > 0 .e. x < 10]
```
Saída:
```text
3.50 3 1 -3 -1
512 -4 0.50 4.50
verdade mentira mentira verdade
```
Condições precisam ser lógicas (`quando n` é erro; escreva `quando n ~= 0`). Para testar se é par: `n resto 2 = 0`.
Estouro de inteiro (fora de -2147483648 até 2147483647), divisão por zero e raiz de negativo param o programa;
se a conta for estática, é erro de compilação (`50000 * 50000`).

### Condicional: `quando` / `contrario`
```quipo
nota é real vale 5.5
quando nota >= 7.0 <<
    mostre["aprovado"]
>> contrario quando nota >= 4.0 <<
    mostre["recuperação"]
>> contrario <<
    mostre["reprovado"]
>>
quando nota > 0.0 << mostre["positiva"] >>
```
Saída:
```text
recuperação
positiva
```
O `contrario` pode vir na mesma linha do `>>` ou na linha seguinte. Não há `senao`, `elif` nem `então`.

### Seleção: `conforme` / `sendo`
`conforme` escolhe pelo valor de uma expressão **inteira**. Cada `sendo` lista valores ou faixas **estáticos**,
separados por vírgula, sem repetir valor. Os ramos precisam cobrir **todos** os valores: termine com `contrario`
(o caso comum). Sem `contrario`, só quando a expressão é de um tipo com faixa e os ramos cobrem a faixa inteira.
```quipo
tipo Mes é inteiro 1 até 12
pontos é inteiro vale 75
conforme pontos <<
    sendo 90 até 100 << mostre["A"] >>
    sendo 70 até 89 << mostre["B"] >>
    sendo 50 até 69 << mostre["C"] >>
    contrario << mostre["D"] >>
>>
m é Mes vale 7
conforme m <<
    sendo 12, 1 até 2 << mostre["verão"] >>
    sendo 3 até 5 << mostre["outono"] >>
    sendo 6 até 8 << mostre["inverno"] >>
    sendo 9 até 11 << mostre["primavera"] >>
>>
```
Saída:
```text
B
inverno
```
Só o ramo escolhido roda (não há "queda" para o seguinte nem `break`). Para um real, use `conforme inteiro_de[x] <<`.

### Repetição: `durante`, `conte`, `basta`
```quipo
k é inteiro vale 1
durante k <= 3 <<
    exiba[k, " "]
    k recebe k + 1
>>
mostre[]
conte i em 1 até 5 <<
    exiba[i * i, " "]
>>
mostre[]
conte i em 10 até 1 pulando -3 <<
    exiba[i, " "]
>>
mostre[]
conte i em 1 até 100 <<
    basta quando i > 4
    exiba[i, " "]
>>
mostre[]
```
Saída:
```text
1 2 3 
1 4 9 16 25 
10 7 4 1 
1 2 3 4 
```
Regras do `conte`:
- Os limites são inteiros (real é erro: use `inteiro_de`), calculados uma vez, e **incluem os dois extremos**.
- `pulando P`: P é estático (literal ou constante) e diferente de zero. **Para contar para trás use `pulando -1`.**
  `conte i em 10 até 1` sem `pulando` negativo é erro de compilação; com limites calculados (`conte i em 1 até n`
  com `n` = 0) o laço só executa zero vezes.
- A variável é criada pelo laço (não a declare antes), é inteira, só existe dentro dele e **não recebe valor**.
  Um `conte` dentro de outro precisa de outro nome; dois `conte` seguidos podem repetir o nome.
- Uma declaração dentro do laço é refeita a cada volta.

`basta` sai do laço mais interno; `basta quando C` sai se `C` for verdade. Os dois só valem dentro de `durante` ou
`conte`. Não existe "pular para a próxima volta" (`continue`): use um `quando`.

### Receitas (funções e procedimentos)
Cabeçalho, numa linha só e nesta ordem (cada parte é opcional):
`receita NOME usa p1 é T1, muda p2 é T2 dá TIPO exige CONDIÇÃO garante CONDIÇÃO <<`
```quipo
receita linha <<
    mostre["----------"]
>>
receita dobro usa n é inteiro dá inteiro <<
    devolva n * 2
>>
receita raiz_segura usa x é real dá real exige x >= 0.0 <<
    devolva raiz[x]
>>
receita soma_ate usa n é inteiro dá inteiro garante devolvido >= 0 <<
    total é inteiro vale 0
    k é inteiro vale n
    durante k > 0 <<
        total recebe total + k
        k recebe k - 1
    >>
    devolva total
>>
receita dobra_todos usa muda v é fileira de inteiro <<
    conte i em primeiro_indice[v] até ultimo_indice[v] <<
        v@i recebe v@i * 2
    >>
>>
receita troca usa muda a é inteiro, muda b é inteiro <<
    aux é inteiro vale a
    a recebe b
    b recebe aux
>>
linha[]
mostre[dobro[21], " ", raiz_segura[2.25], " ", soma_ate[4]]
w é fileira 0 até 2 de inteiro
w@0 recebe 1
w@1 recebe 2
w@2 recebe 3
dobra_todos[w]
troca[w@0, w@2]
mostre[w@0, " ", w@1, " ", w@2]
```
Saída:
```text
----------
42 1.50 10
6 4 2
```
- **Sem `dá`** é procedimento: chame como sentença (`linha[]`), nunca dentro de expressão, e use `devolva` sozinho.
  **Com `dá`**, todo `devolva` tem valor e precisa existir ao menos um; se a execução chegar ao fim sem `devolva`,
  o programa para. O tipo do `dá` é básico ou com faixa (não se devolve fileira nem ficha).
- Sem parâmetros: sem `usa` e sem parênteses (`receita f dá inteiro <<`), chamada `f[]`.
- **Parâmetros sem `muda` são só de leitura** (nem o parâmetro, nem uma posição ou campo dele recebem valor).
  Básicos chegam por valor; fileiras e fichas por referência, sem cópia. **Com `muda`**, a receita altera a variável
  de quem chamou: é a forma de devolver mais de um resultado. O argumento de um `muda` é uma variável, posição, campo
  ou fatia, do tipo **exatamente** igual (nem constante, nem variável do `conte`, nem parâmetro sem `muda`).
- **`v é fileira de T` (sem faixa)** aceita fileiras e fatias de T de qualquer faixa: percorra com
  `primeiro_indice[v]` e `ultimo_indice[v]`. Com faixa (`fileira 1 até 5 de real`), só aceita essa mesma faixa.
  O tipo do elemento é idêntico: `fileira de inteiro` não entra onde se espera `fileira de real`.
- Argumentos: inteiro é aceito onde se espera real (não o contrário); tipo com faixa onde se espera o tipo-base.
- `exige C` é conferido antes do corpo; `garante C` (só com `dá`) a cada `devolva`, e nele `devolvido` é o valor
  devolvido. Se falharem, o programa para com mensagem (eles não desviam o fluxo).
- Receitas ficam no nível do arquivo, **antes de serem chamadas**, e podem chamar a si mesmas (recursão).
  Não há receita dentro de receita. `devolva` fora de receita é erro.
- Uma local não pode repetir o nome de um parâmetro ou de outra local visível.

### Funções nativas
| Nativa | Assinatura | Exemplo |
|---|---|---|
| `mostre[a, ...]` | escreve os valores colados e pula linha; `mostre[]` só pula linha | `mostre["n = ", n]` |
| `exiba[a, ...]` | igual a `mostre`, mas sem pular linha | `exiba[v@i, " "]` |
| `pegue_inteiro[]` | → inteiro: lê uma palavra como `42` ou `-7` | `n é inteiro vale pegue_inteiro[]` |
| `pegue_real[]` | → real: aceita `7`, `7.5` e `-0.25` | `x é real vale pegue_real[]` |
| `pegue_texto[]` | → texto: lê **uma palavra** | `nome é texto vale pegue_texto[]` |
| `acabou[]` | → lógico: verdade se só restam espaços e quebras de linha | `durante .não. acabou[] <<` |
| `soma_de[v]` `produto_de[v]` `maior_de[v]` `menor_de[v]` | fileira ou fatia de inteiro → inteiro; de real → real | `soma_de[v@(1 até n)]` |
| `media_de[v]` | fileira ou fatia numérica → real | `media_de[notas]` |
| `tamanho[x]` | fileira ou fatia → número de posições; texto → número de caracteres | `tamanho["Olá"]` dá 3 |
| `primeiro_indice[v]` `ultimo_indice[v]` | fileira → inteiro | `conte i em primeiro_indice[v] até ultimo_indice[v] <<` |
| `raiz[x]` | número → real | `raiz[16]` dá 4.00 |
| `absoluto[x]` | mantém o tipo | `absoluto[-3]` dá 3 |
| `inteiro_de[x]` | real → inteiro, descarta a parte decimal | `inteiro_de[3.9]` dá 3 |
| `arredonde[x]` | real → inteiro mais próximo (meio vai para longe do zero) | `arredonde[2.5]` dá 3 |

As reduções aceitam fileira de inteiro, real ou tipo com faixa numérico (não de texto nem de lógico), inclusive
uma fileira que é campo (`media_de[a:provas]`). Para somar um campo de uma fileira de fichas use um laço.
Não há nativas além destas (nada de `max`, `min`, `len`, `comprimento`, `leia`, `escreva`, `print`).

### Entrada
Toda leitura pula espaços e quebras de linha e consome **uma palavra**. Então `7 8 9` numa linha ou um por linha dá no
mesmo. `pegue_inteiro[]` diante de `7.5`, ou qualquer leitura numérica diante de `3,5` ou `abc`, para o programa com
`entrada inválida`. **Se o enunciado diz "números" sem garantir que são inteiros, leia com `pegue_real[]`** e guarde
em `real`. Ler depois do fim para o programa com `entrada acabou`: para ler uma quantidade desconhecida, use
`durante .não. acabou[] <<` e leia uma vez por volta. Um nome com espaço ("Ana Lima") são duas palavras.

### Formato da saída
```quipo
mostre[7, 2.5, "a", verdade, 7 / 2]
mostre["x = ", 1, " y = ", mentira]
mostre[3.14159 com 3 casas, " ", 5 com 1 casa, " ", 2.75 com 0 casas, " ", 2.0 com 1 casa]
mostre[]
exiba["sem "]
exiba["quebra"]
mostre[]
mostre["aspas: \"oi\"", " barra: \\"]
```
Saída:
```text
72.50averdade3.50
x = 1 y = mentira
3.142 5.0 3 2.0

sem quebra
aspas: "oi" barra: \
```
O inteiro sai sem casas, o real com 2 casas (arredondado como no `printf` do C) e o lógico como `verdade`/`mentira`.
Com `com N casas` (ou `com 1 casa`), N é estático de 0 a 10 e o inteiro sai como real. O `com` só vale num argumento
numérico de `mostre`/`exiba`. Os textos aceitam `\n`, `\t`, `\"` e `\\`, e ficam numa linha só.

### Nomes
- Um nome começa com letra ou `_`, pode ter acentos, e é comparado **sem maiúsculas e sem acentos**: `Total`,
  `TOTAL` e `total` são o mesmo nome; `média` e `media` também. Declarar `N` e depois `n` dá erro de nome repetido.
- Palavras reservadas (acento e maiúscula também não contam): `inteiro real texto lógico fileira ficha tipo é eh vale
  fixo em de até recebe quando contrário conforme sendo durante conte pulando basta receita usa muda dá exige garante
  devolva devolvido com casas casa verdade mentira quociente resto`.
- Os nomes das nativas (`mostre`, `tamanho`, `raiz`, `soma_de`, `acabou`...) também não podem ser declarados.
- Cuidado com **`de`, `da`, `em`, `com`, `casa`, `tipo`, `texto`, `vale`, `muda`, `resto`, `tamanho`, `raiz`**.
  Por outro lado, `soma`, `media`, `maior`, `menor`, `total`, `qtd`, `valor`, `nome`, `resultado`, `e`, `ou` e
  `nao` são nomes livres.
- Tipos e fichas têm espaço de nomes próprio: `aluno é Aluno` vale. Os campos de cada ficha também.

## 3. NÃO escreva → escreva

### Da versão antiga da Quipo (não vale mais)
| NÃO escreva | Escreva |
|---|---|
| `tipo Nota é real de 0.0 até 10.0` | `tipo Nota é real 0.0 até 10.0` (o `de` só aparece em fileira) |
| `n recebe n - 1` com `n` parâmetro | `k é inteiro vale n` e altere `k`; ou `usa muda n é inteiro` |
| receita que altera `usa v é fileira 1 até N de inteiro` | `usa muda v é fileira de inteiro` |
| `usa v é fileira 1 até 10 de real` para tamanhos variados | `usa v é fileira de real` (qualquer faixa, aceita fatia) |
| chamar a receita antes da linha em que ela é declarada | declare as receitas no começo do arquivo |
| `comprimento[s]` | `tamanho[s]` (conta caracteres) |
| `N` e `n`, `Total` e `total` como nomes diferentes | `QTD` e `n` (maiúsculas e acentos não contam) |
| `conte i em 10 até 1 <<` (para descer) | `conte i em 10 até 1 pulando -1 <<` |
| `media_de[v]` com só `n` posições lidas | `media_de[v@(1 até n)]` |
| `durante verdade` esperando a leitura dar 0 no fim | `durante .não. acabou[] <<` (ler depois do fim para o programa) |
| `.nao.` | `.não.` (as duas funcionam; a especificação usa `.não.`) |

### De Python, C, Java, Pascal e Portugol
| NÃO escreva | Escreva em Quipo |
|---|---|
| `print(x)`, `printf(...)`, `writeln(x)`, `escreva(x)`, `mostre(x)` | `mostre[x]` |
| `print(x, end="")`, `write(x)` | `exiba[x]` |
| `print("x =", x)` (espaço automático) | `mostre["x = ", x]` |
| `"total: " + n`, `f"{x:.2f}"`, `round(x, 1)` | `mostre["total: ", n]`, `mostre[x com 2 casas]`, `mostre[x com 1 casa]` |
| `x = 5`, `x := 5`, `x <- 5`, `x vale 5` | `x recebe 5` |
| `int y = 5;`, `var y: integer;`, `y é inteiro = 5`, `y é inteiro 5` | `y é inteiro vale 5` |
| `a, b é inteiro`, `a é inteiro, b é inteiro` | uma declaração por linha |
| `x += 1`, `x++`, `inc(x)` | `x recebe x + 1` |
| `==`, `!=`, `<>`, `=>`, `=<` | `=`, `~=`, `>=`, `<=` |
| `&&`, `and`, `e`, `\|\|`, `or`, `ou`, `!c`, `not c`, `~c` | `.e.`, `.ou.`, `.não. c` |
| `true`, `False` | `verdade`, `mentira` |
| `if x > 0:`, `if (x > 0) {`, `if x > 0 then begin`, `se x > 0 entao` | `quando x > 0 <<` ... `>>` |
| `else`, `senao`, `elif`, `else if` | `>> contrario <<`, `>> contrario quando c <<` |
| `quando x é 5` | `quando x = 5` (`é` declara, não compara) |
| `switch`, `case`, `escolha ... caso` | `conforme x << sendo 1 << ... >> contrario << ... >> >>` |
| `for k in range(10)`, `for (k=0;k<10;k++)`, `para k de 1 ate 10 faca` | `conte k em 0 até 9 <<` (ou `1 até 10`) |
| `conte k de 1 até 10`, `conte k em 1..10`, `conte k = 1 até 10`, `for k := 1 to 10 do` | `conte k em 1 até 10 <<` |
| `for k := 10 downto 1 do` | `conte k em 10 até 1 pulando -1 <<` |
| `range(0, 10, 2)`, `pulando passo` (variável) | `conte k em 0 até 9 pulando 2 <<` (literal ou constante) |
| `while c:`, `while c do`, `enquanto c faca` | `durante c <<` |
| `break` / `continue` | `basta` (ou `basta quando c`) / não existe: use `quando` |
| `{ }`, `begin end`, `fimse`, `fimpara`, `;` | `<< >>` e uma sentença por linha |
| `def g(n):`, `function g(n: integer): integer;`, `receita g(n é inteiro)` | `receita g usa n é inteiro dá inteiro <<` |
| `procedure p;`, `receita g() dá inteiro`, `usa a é inteiro usa b é real` | `receita p <<`, `receita g dá inteiro <<`, `usa a é inteiro, b é real` |
| `... exige C dá T <<` | `... dá T exige C <<` |
| `return n`, `retorne n`, `result := n` | `devolva n` |
| `f(2)`, `pegue_inteiro` (sem colchetes) | `f[2]`, `pegue_inteiro[]` |
| `v[i]`, `v@i+1` (querendo a posição i+1) | `v@i`, `v@(i + 1)` |
| `p.campo` | `p:campo` |
| `s[0]`, `s@1`, `s + "!"` (s texto) | não existe: texto não tem índice nem concatenação |
| `soma é real vale soma + x` dentro do laço | `soma recebe soma + x` (declarada uma vez, antes do laço) |
| `pegue_inteiro[]` para "números" quaisquer | `pegue_real[]` (aceita `7` e `7.5`) |
| `input()`, `leia[]`, `readln`, `scanf` | `pegue_inteiro[]`, `pegue_real[]`, `pegue_texto[]` |
| `int(r)`, `trunc(r)`, `y é inteiro vale r` (r real) | `inteiro_de[r]` (corta) ou `arredonde[r]` |
| `float(x)` | nada: `y é real vale x` converte |
| `len(v)`, `len(s)` | `tamanho[v]`, `tamanho[s]` |
| `sum(v)`, `max(v)`, `min(v)` | `soma_de[v]`, `maior_de[v]`, `menor_de[v]`, `media_de[v]` |
| `max(a, b)` | `quando` comparando os dois |
| `sqrt(x)`, `abs(x)`, `x ** 2` | `raiz[x]`, `absoluto[x]`, `x ^ 2` |
| `x % 2`, `x mod 2`, `x // 2`, `x div 2`, `y é inteiro vale x / 2` | `x resto 2`, `x quociente 2` |
| `int w[10];`, `array[1..10] of integer`, `fileira 10 de inteiro`, `fileira 1 até 10 inteiro` | `w é fileira 1 até 10 de inteiro` |
| `fileira 1 até x` (x variável) | máximo constante (`MAX é inteiro fixo em 100`) + contador + fatia |
| `mostre[v]` (fileira inteira) | laço com `exiba[v@k, " "]` |
| `1.5e3`, `.5`, `5.`, `3,14` | `1500.0`, `0.5`, `5.0`, `3.14` |
| `'abc'` | `"abc"` (texto só com aspas duplas) |
| `mostre["a",` quebrando a linha | tudo numa linha só |
| `quando x > 0:` ou `quando x > 0 mostre[x]` | `quando x > 0 << mostre[x] >>` |
| `de`, `da`, `tamanho`, `resto`, `raiz` como nome de variável | `dia`, `tam`, `sobra`, `r` |

## 4. Receitas prontas (algoritmos comuns)

### Iteração de N elementos
Pedido típico: "faça uma iteração de 10 elementos". Uma fileira de 10 posições, um `conte` que preenche e outro que
percorre:
```quipo
N é inteiro fixo em 10
v é fileira 1 até N de inteiro
conte i em 1 até N <<
    v@i recebe i * i
>>
conte i em 1 até N <<
    mostre["elemento ", i, ": ", v@i]
>>
mostre["soma: ", soma_de[v]]
```
Saída:
```text
elemento 1: 1
elemento 2: 4
elemento 3: 9
elemento 4: 16
elemento 5: 25
elemento 6: 36
elemento 7: 49
elemento 8: 64
elemento 9: 81
elemento 10: 100
soma: 385
```

### Ler N valores e calcular a média
Com a quantidade fixa (10 números), basta um acumulador:
```quipo
soma é real vale 0.0
conte i em 1 até 10 <<
    soma recebe soma + pegue_real[]
>>
mostre["Média: ", soma / 10 com 2 casas]
```
Entrada:
```text
7.5 8 6.25 9 10
5.5 4 7 8.75 3
```
Saída:
```text
Média: 6.90
```
Com a quantidade lida da entrada, guarde numa fileira com máximo e use a fatia do que foi lido:
```quipo
MAX é inteiro fixo em 100
notas é fileira 1 até MAX de real
n é inteiro vale pegue_inteiro[]
quando n < 1 .ou. n > MAX <<
    mostre["quantidade inválida"]
>> contrario <<
    conte i em 1 até n <<
        notas@i recebe pegue_real[]
    >>
    mostre["Média: ", media_de[notas@(1 até n)] com 2 casas]
    acima é inteiro vale 0
    m é real vale media_de[notas@(1 até n)]
    conte i em 1 até n <<
        quando notas@i > m << acima recebe acima + 1 >>
    >>
    mostre["Acima da média: ", acima]
>>
```
Entrada:
```text
4
7.5 8 6 9.25
```
Saída:
```text
Média: 7.69
Acima da média: 2
```

### Maior e menor
Comece o maior e o menor no **primeiro valor lido** (e não em 0), para funcionar com números negativos:
```quipo
x é real vale pegue_real[]
maior é real vale x
menor é real vale x
conte i em 2 até 20 <<
    x recebe pegue_real[]
    quando x > maior << maior recebe x >>
    quando x < menor << menor recebe x >>
>>
mostre["Maior: ", maior]
mostre["Menor: ", menor]
```
Entrada:
```text
12 -5 33.5 7 0 -18 41.25 9 15 41
2.5 -3 27 38 6 19.75 40.9 11 -7 30
```
Saída:
```text
Maior: 41.25
Menor: -18.00
```
Com os valores já numa fileira, use `maior_de[v]` e `menor_de[v]`. Para a **posição** do maior, guarde o índice:
```quipo
v é fileira 1 até 5 de inteiro
conte i em 1 até 5 << v@i recebe pegue_inteiro[] >>
pos é inteiro vale 1
conte i em 2 até 5 <<
    quando v@i > v@pos << pos recebe i >>
>>
mostre["maior: ", maior_de[v], " na posição ", pos, "; menor: ", menor_de[v]]
```
Entrada:
```text
4 9 -2 9 7
```
Saída:
```text
maior: 9 na posição 2; menor: -2
```

### Fibonacci
Os N primeiros termos (N lido), um por linha. Com `inteiro` de 32 bits, cabem até 45 termos neste laço:
```quipo
n é inteiro vale pegue_inteiro[]
a é inteiro vale 0
b é inteiro vale 1
conte i em 1 até n <<
    mostre[a]
    prox é inteiro vale a + b
    a recebe b
    b recebe prox
>>
```
Entrada:
```text
8
```
Saída:
```text
0
1
1
2
3
5
8
13
```
Para os termos na mesma linha, troque `mostre[a]` por `exiba[a, " "]` e ponha `mostre[]` depois do laço.
Versão recursiva (lenta para n grande, mas mostra `exige`):
```quipo
receita fib usa n é inteiro dá inteiro exige n >= 1 .e. n <= 46 <<
    quando n <= 2 << devolva 1 >>
    devolva fib[n - 1] + fib[n - 2]
>>
conte i em 1 até 10 <<
    exiba[fib[i], " "]
>>
mostre[]
```
Saída:
```text
1 1 2 3 5 8 13 21 34 55 
```

### Fatorial recursivo
`13!` não cabe em 32 bits; a exigência impede o estouro:
```quipo
receita fatorial usa n é inteiro dá inteiro exige n >= 0 .e. n <= 12 <<
    quando n <= 1 << devolva 1 >>
    devolva n * fatorial[n - 1]
>>
n é inteiro vale pegue_inteiro[]
mostre[n, "! = ", fatorial[n]]
```
Entrada:
```text
5
```
Saída:
```text
5! = 120
```
Com a entrada `13`, o programa para com `Erro de execução na linha 6: exigência de 'fatorial' não atendida`.

### Ordenação
Receita com `muda` e `fileira de inteiro` (sem faixa), que serve para qualquer fileira e fatia. Ordenação por seleção:
```quipo
receita ordena usa muda v é fileira de inteiro <<
    conte i em primeiro_indice[v] até ultimo_indice[v] - 1 <<
        menor é inteiro vale i
        conte j em i + 1 até ultimo_indice[v] <<
            quando v@j < v@menor << menor recebe j >>
        >>
        aux é inteiro vale v@i
        v@i recebe v@menor
        v@menor recebe aux
    >>
>>
N é inteiro fixo em 5
numeros é fileira 1 até N de inteiro
conte i em 1 até N << numeros@i recebe pegue_inteiro[] >>
ordena[numeros]
exiba[numeros@1]
conte i em 2 até N << exiba[" ", numeros@i] >>
mostre[]
```
Entrada:
```text
42 7 19 -3 10
```
Saída:
```text
-3 7 10 19 42
```
Para ordem decrescente, troque `<` por `>` no `quando`. Para ordenar só os `n` primeiros lidos: `ordena[v@(1 até n)]`.
Para ordenar fichas, troque a ficha inteira (ficha não usa `vale`): `aux é Aluno`, `aux recebe t@i`,
`t@i recebe t@j`, `t@j recebe aux` (veja o boletim na seção 5).

### Busca linear e busca binária
A busca binária exige a fileira ordenada. As duas devolvem 0 quando não acham (a fileira começa em 1):
```quipo
receita posicao usa v é fileira de inteiro, x é inteiro dá inteiro <<
    conte i em primeiro_indice[v] até ultimo_indice[v] <<
        quando v@i = x << devolva i >>
    >>
    devolva 0
>>
receita busca_binaria usa v é fileira de inteiro, x é inteiro dá inteiro <<
    ini é inteiro vale primeiro_indice[v]
    fim é inteiro vale ultimo_indice[v]
    durante ini <= fim <<
        meio é inteiro vale (ini + fim) quociente 2
        quando v@meio = x <<
            devolva meio
        >> contrario quando v@meio < x <<
            ini recebe meio + 1
        >> contrario <<
            fim recebe meio - 1
        >>
    >>
    devolva 0
>>
N é inteiro fixo em 8
cod é fileira 1 até N de inteiro
conte i em 1 até N << cod@i recebe pegue_inteiro[] >>
durante .não. acabou[] <<
    x é inteiro vale pegue_inteiro[]
    p é inteiro vale busca_binaria[cod, x]
    quando p = 0 <<
        mostre[x, ": não encontrado"]
    >> contrario <<
        mostre[x, ": posição ", p, " (linear: ", posicao[cod, x], ")"]
    >>
>>
```
Entrada:
```text
3 7 10 19 21 42 56 88
19 5 88
```
Saída:
```text
19: posição 4 (linear: 4)
5: não encontrado
88: posição 8 (linear: 8)
```

### Contagem
Contar pares entre N números lidos e somar os ímpares:
```quipo
pares é inteiro vale 0
soma_impares é inteiro vale 0
conte i em 1 até 6 <<
    x é inteiro vale pegue_inteiro[]
    quando x resto 2 = 0 <<
        pares recebe pares + 1
    >> contrario <<
        soma_impares recebe soma_impares + x
    >>
>>
mostre["Pares: ", pares]
mostre["Soma dos ímpares: ", soma_impares]
```
Entrada:
```text
4 7 10 -3 8 5
```
Saída:
```text
Pares: 3
Soma dos ímpares: 9
```
Frequência de cada valor (uma fileira com índices de 0 até 10), lendo até a entrada acabar ou aparecer um negativo:
```quipo
freq é fileira 0 até 10 de inteiro
fora é inteiro vale 0
durante .não. acabou[] <<
    nota é inteiro vale pegue_inteiro[]
    basta quando nota < 0
    quando nota <= 10 <<
        freq@nota recebe freq@nota + 1
    >> contrario <<
        fora recebe fora + 1
    >>
>>
conte k em 0 até 10 <<
    quando freq@k > 0 << mostre[k, ": ", freq@k] >>
>>
mostre["fora da faixa: ", fora]
```
Entrada:
```text
7 10 7 0 12 3 7 -1 5
```
Saída:
```text
0: 1
3: 1
7: 3
10: 1
fora da faixa: 1
```

### Ler até a entrada acabar
Quantidade desconhecida: teste `acabou[]` antes de cada leitura.
```quipo
qtd é inteiro vale 0
soma é real vale 0.0
durante .não. acabou[] <<
    x é real vale pegue_real[]
    soma recebe soma + x
    qtd recebe qtd + 1
>>
quando qtd > 0 <<
    mostre["Lidos: ", qtd, "  Média: ", soma / qtd com 2 casas]
>> contrario <<
    mostre["Nenhum valor"]
>>
```
Entrada:
```text
3 4.5
10
```
Saída:
```text
Lidos: 3  Média: 5.83
```
Para guardar o que foi lido, use uma fileira com máximo e a fatia:
```quipo
MAX é inteiro fixo em 100
dados é fileira 1 até MAX de inteiro
n é inteiro vale 0
durante .não. acabou[] .e. n < MAX <<
    n recebe n + 1
    dados@n recebe pegue_inteiro[]
>>
quando n > 0 <<
    mostre["lidos: ", n, ", soma: ", soma_de[dados@(1 até n)], ", maior: ", maior_de[dados@(1 até n)]]
>>
```
Entrada:
```text
5 -2 17 8
```
Saída:
```text
lidos: 4, soma: 28, maior: 17
```
Um `durante verdade` que espera um negativo **para o programa** se a entrada acabar antes (`entrada acabou`): prefira
`durante .não. acabou[]` com `basta quando x < 0`.

### Inverter uma fileira
Troca as posições das pontas até o meio:
```quipo
N é inteiro fixo em 6
v é fileira 1 até N de inteiro
conte i em 1 até N << v@i recebe pegue_inteiro[] >>
conte i em 1 até N quociente 2 <<
    aux é inteiro vale v@i
    v@i recebe v@(N + 1 - i)
    v@(N + 1 - i) recebe aux
>>
conte i em 1 até N << exiba[v@i, " "] >>
mostre[]
```
Entrada:
```text
1 2 3 4 5 6
```
Saída:
```text
6 5 4 3 2 1 
```
Para só mostrar de trás para frente: `conte i em N até 1 pulando -1 << mostre[v@i] >>`.

### Tabuada
```quipo
n é inteiro vale pegue_inteiro[]
conte i em 1 até 10 <<
    mostre[n, " x ", i, " = ", n * i]
>>
```
Entrada:
```text
7
```
Saída:
```text
7 x 1 = 7
7 x 2 = 14
7 x 3 = 21
7 x 4 = 28
7 x 5 = 35
7 x 6 = 42
7 x 7 = 49
7 x 8 = 56
7 x 9 = 63
7 x 10 = 70
```

### Ficha de aluno com média
Campo que é fileira, redução sobre o campo e receita que recebe a ficha (só leitura, sem cópia):
```quipo
ficha Aluno <<
    nome é texto
    provas é fileira 1 até 3 de real
>>
receita media_aluno usa a é Aluno dá real <<
    devolva media_de[a:provas]
>>
turma é fileira 1 até 3 de Aluno
conte i em 1 até 3 <<
    turma@i:nome recebe pegue_texto[]
    conte k em 1 até 3 <<
        turma@i:provas@k recebe pegue_real[]
    >>
>>
melhor é inteiro vale 1
conte i em 1 até 3 <<
    mostre[turma@i:nome, ": ", media_aluno[turma@i] com 1 casa]
    quando media_aluno[turma@i] > media_aluno[turma@melhor] << melhor recebe i >>
>>
mostre["Melhor: ", turma@melhor:nome]
```
Entrada:
```text
Ana 8 7.5 9
Bruno 5 4 6.5
Caio 10 9 9.5
```
Saída:
```text
Ana: 8.2
Bruno: 5.2
Caio: 9.5
Melhor: Caio
```

### Validar uma nota com tipo com faixa
Guardar um valor fora da faixa num tipo com faixa **para o programa** (é a proteção do tipo). Para recusar um valor
sem parar, leia num `real` comum, confira com `quando` e só então guarde no tipo com faixa:
```quipo
tipo Nota é real 0.0 até 10.0
receita conceito usa n é Nota dá texto <<
    conforme inteiro_de[n] <<
        sendo 9 até 10 << devolva "A" >>
        sendo 7 até 8 << devolva "B" >>
        sendo 5 até 6 << devolva "C" >>
        contrario << devolva "D" >>
    >>
>>
validas é inteiro vale 0
durante .não. acabou[] <<
    x é real vale pegue_real[]
    quando x < 0.0 .ou. x > 10.0 <<
        mostre[x, ": nota inválida"]
    >> contrario <<
        n é Nota vale x
        validas recebe validas + 1
        mostre[n, ": ", conceito[n]]
    >>
>>
mostre["Válidas: ", validas]
```
Entrada:
```text
9.5 11 7 -1 4.25
```
Saída:
```text
9.50: A
11.00: nota inválida
7.00: B
-1.00: nota inválida
4.25: D
Válidas: 3
```
Lendo direto no tipo (`n é Nota vale pegue_real[]`), a entrada `11` para o programa com
`Erro de execução na linha 2: valor 11.0 fora da faixa 0.0 até 10.0 do tipo 'Nota'`.

## 5. Programas completos

### Caixa: lê até a entrada acabar
```quipo
# Caixa: lê pares "produto valor" até a entrada acabar
total é real vale 0.0
qtd é inteiro vale 0
acima é inteiro vale 0
maior_valor é real vale 0.0
maior_nome é texto vale ""
durante .não. acabou[] <<
    produto é texto vale pegue_texto[]
    valor é real vale pegue_real[]
    qtd recebe qtd + 1
    total recebe total + valor
    quando valor > 100.0 << acima recebe acima + 1 >>
    quando qtd = 1 .ou. valor > maior_valor <<
        maior_valor recebe valor
        maior_nome recebe produto
    >>
>>
quando qtd > 0 <<
    mostre["Vendas: ", qtd, "  Total: ", total]
    mostre["Valor médio: ", total / qtd]
    mostre["Maior: ", maior_nome, " (", maior_valor, ")"]
    mostre["Acima de 100: ", acima * 100.0 / qtd com 1 casa, "%"]
>> contrario <<
    mostre["Nenhuma venda"]
>>
```
Entrada:
```text
caneta 3.50
mochila 189.90
caderno 22
fone 120.00
lapis 1.25
agenda 35.75
```
Saída:
```text
Vendas: 6  Total: 372.40
Valor médio: 62.07
Maior: mochila (189.90)
Acima de 100: 33.3%
```

### Temperaturas com tipo com faixa e reduções
```quipo
# lê as temperaturas de uma semana e resume os dados
tipo Celsius é real -50.0 até 60.0
DIAS é inteiro fixo em 7
LIMITE é Celsius fixo em 30.0
temp é fileira 1 até DIAS de Celsius
conte d em 1 até DIAS <<
    temp@d recebe pegue_real[]
>>
m é real vale media_de[temp]
mostre["Máxima: ", maior_de[temp], "  Mínima: ", menor_de[temp]]
mostre["Amplitude: ", maior_de[temp] - menor_de[temp] com 1 casa]
exiba["Dias acima da média (", m com 1 casa, "):"]
conte d em 1 até DIAS <<
    quando temp@d > m << exiba[" ", d] >>
>>
mostre[]
quentes é inteiro vale 0
conte d em 1 até DIAS <<
    quando temp@d > LIMITE << quentes recebe quentes + 1 >>
>>
mostre["Dias acima de ", LIMITE com 0 casas, " graus: ", quentes]
```
Entrada:
```text
28.5 31 29.2 33.8 27 30.1 26.4
```
Saída:
```text
Máxima: 33.80  Mínima: 26.40
Amplitude: 7.4
Dias acima da média (29.4): 2 4 6
Dias acima de 30 graus: 3
```

### Boletim com fichas, ordenação e `conforme`
```quipo
# Boletim: lê nome e 3 notas de cada aluno, ordena pela média e mostra o conceito
N é inteiro fixo em 4
tipo Nota é real 0.0 até 10.0
ficha Aluno <<
    nome é texto
    notas é fileira 1 até 3 de Nota
    media é real
>>

receita conceito usa m é real dá texto exige m >= 0.0 .e. m <= 10.0 <<
    conforme inteiro_de[m] <<
        sendo 9 até 10 << devolva "excelente" >>
        sendo 7 até 8 << devolva "bom" >>
        sendo 5 até 6 << devolva "regular" >>
        contrario << devolva "insuficiente" >>
    >>
>>

receita ordena_por_media usa muda t é fileira de Aluno <<
    conte i em primeiro_indice[t] até ultimo_indice[t] - 1 <<
        conte j em i + 1 até ultimo_indice[t] <<
            quando t@j:media > t@i:media <<
                aux é Aluno
                aux recebe t@i
                t@i recebe t@j
                t@j recebe aux
            >>
        >>
    >>
>>

turma é fileira 1 até N de Aluno
conte i em 1 até N <<
    turma@i:nome recebe pegue_texto[]
    conte k em 1 até 3 <<
        turma@i:notas@k recebe pegue_real[]
    >>
    turma@i:media recebe media_de[turma@i:notas]
>>
ordena_por_media[turma]
conte i em 1 até N <<
    mostre[i, ". ", turma@i:nome, ": ", turma@i:media com 1 casa, " (", conceito[turma@i:media], ")"]
>>
```
Entrada:
```text
Ana 8 7.5 9
Bruno 5 4 6.5
Caio 2 3.5 1
Duda 10 9 9.5
```
Saída:
```text
1. Duda: 9.5 (excelente)
2. Ana: 8.2 (bom)
3. Bruno: 5.2 (regular)
4. Caio: 2.2 (insuficiente)
```

### Receitas recursivas, `exige`, `garante` e receita lógica
```quipo
receita mdc usa a é inteiro, b é inteiro dá inteiro exige a >= 0 .e. b >= 0 <<
    quando b = 0 << devolva a >>
    devolva mdc[b, a resto b]
>>

receita eh_primo usa n é inteiro dá lógico <<
    quando n < 2 << devolva mentira >>
    d é inteiro vale 2
    durante d * d <= n <<
        quando n resto d = 0 << devolva mentira >>
        d recebe d + 1
    >>
    devolva verdade
>>

receita potencia usa base é real, expoente é inteiro dá real exige expoente >= 0 <<
    quando expoente = 0 << devolva 1.0 >>
    devolva base * potencia[base, expoente - 1]
>>

receita divide usa a é inteiro, b é inteiro, muda q é inteiro, muda r é inteiro exige b > 0 <<
    q recebe a quociente b
    r recebe a resto b
>>

exiba["Primos até 30:"]
conte n em 1 até 30 <<
    quando eh_primo[n] << exiba[" ", n] >>
>>
mostre[]
a é inteiro vale pegue_inteiro[]
b é inteiro vale pegue_inteiro[]
mostre["mdc(", a, ", ", b, ") = ", mdc[a, b]]
mostre["1.5 elevado a 4 = ", potencia[1.5, 4] com 4 casas]
mostre[a, " é primo? ", eh_primo[a]]
q é inteiro
r é inteiro
divide[a, b, q, r]
mostre[a, " = ", b, " * ", q, " + ", r]
```
Entrada:
```text
84 36
```
Saída:
```text
Primos até 30: 2 3 5 7 11 13 17 19 23 29
mdc(84, 36) = 12
1.5 elevado a 4 = 5.0625
84 é primo? mentira
84 = 36 * 2 + 12
```

## 6. Erros frequentes (mensagem real → correção)

### Erros de compilação
O formato é `Erro <léxico|sintático|semântico> na linha N: <mensagem>`, na saída padrão. As fases rodam em ordem e
param na primeira que achar erro: havendo erro léxico, só os léxicos aparecem (todos); senão, só o **primeiro** erro
sintático; senão, todos os semânticos. Por isso, depois de corrigir um erro podem aparecer outros.

| Mensagem | Correção |
|---|---|
| `'=' só compara; a atribuição é feita com recebe (x recebe 5)` | `x recebe 5`; na declaração, `vale` |
| `'vale' só aparece na declaração (x é TIPO vale ...); para mudar o valor use x recebe ...` | `x recebe 5` |
| `o valor inicial usa vale, não '=': escreva x é inteiro vale 5` | `x é inteiro vale 5` |
| `para dar valor inicial use vale: escreva x é inteiro vale 5` | falta o `vale` |
| `':=' não existe na Quipo; a atribuição é feita com recebe` | `x recebe 5` |
| `'(' inesperado: chamadas usam colchetes, como mostre[x]` | `mostre[x]`, `f[a]` |
| `'print' não existe; use mostre[...]` | `mostre[x]` (`input` → `pegue_inteiro[]`...) |
| `'pegue_inteiro' é receita; toda chamada usa colchetes: pegue_inteiro[...]` | `pegue_inteiro[]` |
| `sentença incompleta: para chamar uma receita escreva pegue_inteiro[...]` | `pegue_inteiro[]` (o mesmo para `continue`, `begin`...: não existem) |
| `não se atribui a uma chamada; posição de fileira usa @: v@1 recebe ...` | `v@1 recebe 2` |
| `'v' não é receita; posição de fileira usa @ (v@1)` | `mostre[v@i]` |
| `índice calculado vai entre parênteses: escreva v@(i + 1) recebe ...` | `v@(i + 1)` |
| `o campo de ficha usa ':', não '.': escreva p:nome` | `p:nome` |
| `'e' não é operador; para a conjunção use .e.` | `.e.` `.ou.` `.não.` |
| `'ou' não é operador; use .ou.` | `.ou.` |
| `'&&' não existe na Quipo; use .e.` | `.e.` (`'\|\|'` → `.ou.`, `'!'` → `.não.`) |
| `'~' não existe na Quipo; para negar use .não. (o diferente é ~=, com o = colado)` | `.não. c` |
| `'not' não existe; use .não.` | `.não. c` (`and` → `.e.`, `or` → `.ou.`) |
| `'.and.' não existe; os lógicos são .e. .ou. .não.` | `.e.` |
| `'==' não existe na Quipo; use = para comparar` | `=` |
| `'!=' não existe na Quipo; use ~= para diferente` | `~=` (também para `<>`) |
| `'%' não existe na Quipo; use resto` | `x resto 2` |
| `';' não existe na Quipo; escreva uma sentença por linha` | tire o `;` |
| `'{' não existe na Quipo; blocos usam << e >>` | `<< ... >>` |
| `'..' não existe na Quipo; faixas usam até (1 até 10)` | `1 até 10` |
| `'+=' não existe na Quipo; escreva x recebe x + ...` | `x recebe x + 1` (o mesmo para `++`) |
| `'<' inesperado: comparações não se encadeiam; use a < b .e. b < c` | separe com `.e.` |
| `depois de uma comparação, a negação precisa de parênteses: a = (.não. b)` | `a = (.não. b)` |
| `'1e3' não existe; escreva o real por extenso (1000.0)` | `1000.0` |
| `'.5' não é um real: escreva 0.5 (dígitos dos dois lados do ponto)` | `0.5` |
| `o real usa ponto, não vírgula: escreva 3.14` | `3.14` |
| `caractere inválido '''` | texto usa aspas duplas: `"abc"` |
| `texto sem aspas de fechamento (o texto fica numa linha só, entre aspas)` | feche as aspas na mesma linha |
| `'if' não existe; use quando c << ... >>` | `quando` (`while` → `durante`, `for` → `conte`, `return` → `devolva`, `int` → `inteiro`, `def`/`function` → `receita`) |
| `'else' não existe; use contrario` | `>> contrario <<` (o mesmo para `senão`) |
| `'elif' não existe; use contrario quando c << ... >>` | `>> contrario quando c <<` |
| `'break' não existe; use basta` | `basta` ou `basta quando c` |
| `'then' não existe na Quipo: depois do cabeçalho vem direto o '<<' (quando CONDIÇÃO << ... >>)` | tire o `then`/`entao`/`do`/`faca` |
| `falta '<<' depois do cabeçalho: quando CONDIÇÃO << ... >>` | `quando c << mostre[x] >>` |
| `o ':' não abre bloco na Quipo; use << e >>: quando CONDIÇÃO << ... >>` | `quando c <<` |
| `'é' declara, não compara; para comparar use =: x = ...` | `quando x = 5 <<` |
| `'contrario' precisa vir logo depois do bloco de um 'quando': quando CONDIÇÃO << ... >> contrario << ... >>` | nada entre o `>>` do `quando` e o `contrario` |
| `falta o bloco << ... >> do 'quando' antes do 'contrario'` | `quando c << ... >> contrario << ... >>` |
| `o programa terminou antes do esperado: o bloco aberto com '<<' na linha 2 não foi fechado com '>>'` | feche cada `<<` |
| `a linha terminou antes do esperado (não há continuação de linha)` | ponha a sentença inteira numa linha |
| `o 'conte' se escreve: conte i em INÍCIO até FIM << ... >>` | `em` (não `de`, `=`) e `até` (não `to`, `downto`) |
| `',' inesperado` | uma declaração por linha (`a é inteiro` e `b é inteiro`) |
| `'*' inesperado` | não existe `**`: `x ^ 2` |
| `'mod' inesperado` | a palavra apontada não existe na Quipo: `mod` → `resto`, `div` → `quociente` |
| `'x' inesperado` | a palavra antes de `x` não existe na Quipo: `switch x` ou `escolha x` → `conforme x <<` |
| `a fileira se escreve: fileira INÍCIO até FIM de TIPO (por exemplo, fileira 1 até 10 de real)` | `fileira 1 até 10 de real` |
| `falta o 'de' antes do tipo do elemento: fileira INÍCIO até FIM de inteiro` | `fileira 1 até 10 de inteiro` |
| `fileira sem faixa (fileira de TIPO) só existe em parâmetro de receita; aqui escreva fileira INÍCIO até FIM de TIPO` | dê a faixa |
| `não há fileira de fileira: o elemento é tipo básico, tipo com faixa ou ficha` | use uma ficha com campo fileira, ou uma fileira só com `linha * COLUNAS + coluna` |
| `o tipo com faixa não leva 'de': escreva tipo Nota é real 0.0 até 10.0 (o 'de' só aparece em fileira)` | tire o `de` |
| `os parâmetros vêm depois de 'usa', sem parênteses: receita f usa NOME é TIPO, NOME é TIPO dá TIPO << ... >>` | `receita f usa n é inteiro dá inteiro <<` |
| `receita sem parâmetros não leva parênteses: escreva receita f << ... >> ou receita f dá TIPO << ... >>` | tire o `()` |
| `os parâmetros vêm num só 'usa', separados por vírgula: usa a é inteiro, b é inteiro` | um `usa` só |
| `a ordem do cabeçalho é: receita f usa PARÂMETROS dá TIPO exige CONDIÇÃO garante CONDIÇÃO << ... >> (cada parte é opcional, mas vem nessa ordem)` | reordene o cabeçalho |
| `o cabeçalho fica numa linha só (não há continuação de linha): junte o 'dá' à linha 1` | cabeçalho numa linha |
| `'receita' só pode ser declarada no nível do arquivo, fora de qualquer << >> (o bloco aberto com '<<' na linha 1 ainda não foi fechado)` | vale também para `ficha` e `tipo` (ou falta um `>>` antes) |
| `uma receita devolve tipo básico ou com faixa (não se devolve fileira nem ficha)` | preencha um parâmetro `muda` |
| `'resto' é palavra reservada e não pode ser usada como nome` | troque o nome (`sobra`) |
| `'tamanho' é nome de função nativa e não pode ser declarado` | troque o nome (`tam`) |
| `'n' já foi declarado na linha 1 (maiúsculas e acentos não contam: 'n' e 'N' são o mesmo nome)` | use nomes diferentes de verdade (`QTD` e `n`) |
| `'x' já foi declarado na linha 1` | declare uma vez e depois use `recebe` |
| `'i' já foi declarado na linha 1; uma local não pode repetir outra local ou parâmetro visível` | `conte` interno com outro nome; local com nome diferente do parâmetro |
| `'totl' não foi declarado` | declare antes de usar e confira a grafia (ou a variável é local de outro bloco, ou é a do `conte` usada fora dele) |
| `'x' é usado antes de ser declarado (linha 2)` | mova a declaração para cima do primeiro uso |
| `'t' é usado antes de ser declarado (linha 4); uma receita só enxerga as globais declaradas antes dela` | mova a global para cima da receita ou passe-a por parâmetro |
| `'dobro' é chamada antes de ser declarada` | mova a receita para cima da chamada |
| `'true' não foi declarado; na Quipo use verdade` | `verdade` / `mentira` |
| `o tipo 'int' não foi declarado; na Quipo use inteiro` | `inteiro`, `real`, `texto`, `lógico` |
| `'print' não foi declarada; na Quipo use mostre[...]` | `mostre[...]` (também para `writeln`, `escreva`) |
| `'input' não foi declarada; na Quipo use pegue_inteiro[], pegue_real[] ou pegue_texto[]` | `pegue_...[]` (também para `leia`) |
| `'comprimento' não foi declarada; na Quipo use tamanho[...]` | `tamanho[s]` (também para `len`) |
| `'max' não foi declarada; na Quipo use maior_de[...]` | `maior_de[v]`, ou um `quando` entre dois valores |
| `'sqrt' não foi declarada; na Quipo use raiz[...]` | `raiz[x]` (`abs` → `absoluto`) |
| `um real não vira inteiro sozinho; use inteiro_de[...] ou arredonde[...]` | `/` dá real: use `quociente`, `inteiro_de[...]`, `arredonde[...]` ou declare `real` |
| `'quociente' é só para inteiros; para reais use /` | use `/` com reais ou converta com `inteiro_de` |
| `não existe concatenação de texto; use mostre["total: ", n]` | `mostre["a", n]` |
| `não se ordena texto com inteiro` | compare valores do mesmo tipo |
| `valores lógicos não são ordenados; use = ou ~=` | `=` ou `~=` |
| `.não. nega um valor lógico, não inteiro` | compare antes: `.não. (n = 0)` |
| `a condição precisa ser lógica (um número não é verdadeiro nem falso)` | compare: `quando n ~= 0` |
| `o início e o fim do conte precisam ser inteiros` | `inteiro_de[...]` ou `quociente` |
| `'i' é a variável do conte e não pode receber atribuição; para mexer no contador use durante` | use `durante` com uma variável própria |
| `este conte nunca executa (10 até 1 com passo 1); para contar para trás use pulando -1` | `pulando -1` |
| `o passo (pulando) precisa ser estático (literais, constantes e contas)` | `pulando 2` ou `pulando PASSO` (constante) |
| `o passo (pulando) não pode ser zero` | `pulando 1` ou `pulando -1` |
| `basta só pode aparecer dentro de durante ou conte` | use `basta` só dentro de um laço |
| `o limite da fileira precisa ser estático (literais, constantes e contas)` | `MAX é inteiro fixo em 100` + contador + fatia |
| `índice 6 fora da faixa 1 até 5 da fileira 'v'` | respeite a faixa declarada |
| `valor 11.0 fora da faixa 0.0 até 10.0 do tipo 'Nota'` | o valor fixo não cabe no tipo com faixa |
| `'s' não é fileira; '@' acessa posição de fileira` | texto não tem índice |
| `'K' é constante e não pode receber atribuição` | use uma variável (`vale`) se o valor muda |
| `'mostre' mostra valores básicos; fileiras e fichas não são mostradas inteiras` | mostre elemento a elemento ou campo a campo |
| `fileiras não são atribuídas inteiras; copie posição por posição` | laço copiando `w@i recebe v@i` (fichas, sim, são copiadas inteiras) |
| `fileiras e fichas não são comparadas inteiras` | compare campo a campo ou posição a posição |
| `com N casas só se aplica a valor numérico` | tire o `com` |
| `o número de casas vai de 0 a 10` | `com 2 casas` |
| `'soma_de' recebe uma fileira numérica (de inteiro, real ou tipo com faixa)` | some num laço ou use outra fileira |
| `conforme não cobre todos os valores; acrescente contrario` | `contrario << ... >>` no fim |
| `conforme escolhe por um valor inteiro` | `conforme inteiro_de[x] <<` |
| `o valor do sendo precisa ser estático (literais, constantes e contas)` | use `quando` para comparar com variáveis |
| `o valor 1 já aparece no sendo da linha 3` | cada valor num só `sendo` |
| `'n' é parâmetro só de leitura; declare-o com muda ou copie para uma local` | `usa muda n é ...` ou `k é inteiro vale n` |
| `'v' é parâmetro só de leitura; declare-o com muda ou copie para uma local` | a fileira recebida precisa de `muda` para ser alterada |
| `o argumento de 'a' de 'troca' (muda) precisa ser variável, posição, campo ou fatia` | passe uma variável, não um número ou conta |
| `'a' de 'troca' é muda e espera exatamente real, veio inteiro` | declare a variável com o tipo exato do parâmetro |
| `'K' é constante e não pode ser passado a um parâmetro muda` | copie para uma variável |
| `a receita 'g' tem dá mas nenhum devolva` | inclua `devolva valor` |
| `'z' é procedimento (sem dá); use devolva sozinho` | acrescente `dá TIPO` ou use `devolva` sozinho |
| `'g' é procedimento (não tem dá) e não pode ser usado em expressão` | dê `dá TIPO` à receita ou chame-a como sentença |
| `'g' recebe 1 argumento(s), mas foram passados 2` | acerte o número de argumentos |
| `'v' de 'g' só aceita fileira 1 até 5; para aceitar qualquer faixa declare-o como fileira de inteiro` | `usa v é fileira de inteiro` |
| `'v' de 'g' espera fileira de real, veio fileira de inteiro (o tipo do elemento precisa ser idêntico)` | declare as duas com o mesmo tipo de elemento |
| `uma fatia só aparece como argumento de nativa ou de parâmetro 'fileira de T'` | não mostre nem guarde a fatia; passe-a a `soma_de`, `media_de`... ou a `usa v é fileira de T` |
| `garante só existe em receita com dá` | tire o `garante` ou dê `dá TIPO` |
| `devolvido só aparece em garante` | use uma variável sua |
| `devolva só pode aparecer dentro de uma receita` | para encerrar um laço use `basta` |

### Erros de execução
O programa compilou, mas parou: a mensagem sai na saída de erro, com a linha, e o código de saída é 1. O que já foi
escrito antes continua na tela.

| Mensagem | Causa e correção |
|---|---|
| `entrada acabou` | leu mais valores do que a entrada tinha: confira a quantidade ou use `durante .não. acabou[]` |
| `entrada inválida: esperado um inteiro` | a palavra lida não é inteira (`7.5`, `3,5`, `abc`): leia com `pegue_real[]` ou confira a entrada |
| `índice 4 fora da faixa 1 até 3 da fileira 'v'` | o laço passou do fim da fileira: confira os limites do `conte` |
| `fatia 1 até 5 fora da faixa 1 até 3 da fileira 'v'` | a fatia passou do fim: limite `n` pelo tamanho da fileira |
| `valor 11.0 fora da faixa 0.0 até 10.0 do tipo 'Nota'` | o valor guardado no tipo com faixa saiu da faixa: valide antes com `quando` |
| `divisão por zero` | confira o divisor antes de dividir (`/`, `quociente`, `resto`) |
| `estouro de inteiro` | o resultado passou de 2147483647: use `real` ou limite a entrada |
| `exigência de 'f' não atendida` | a chamada não cumpriu o `exige`: confira o argumento antes de chamar |
| `receita 'f' terminou sem devolva` | algum caminho da receita chega ao `>>` sem `devolva`: ponha um `devolva` no fim |
| `fileira vazia em 'media_de'` | `media_de`, `maior_de` ou `menor_de` de uma fatia vazia (`n` = 0): teste `quando n > 0` |

## 7. Checklist antes de responder

1. Cada sentença está numa linha só, sem `;` e sem `{ }`, e todo `<<` foi fechado com `>>`?
2. Toda declaração é `nome é TIPO [vale ...]`, uma por linha, e todas as atribuições usam `recebe`?
3. Todas as chamadas, inclusive `mostre[]`, `pegue_inteiro[]` e as receitas, usam colchetes?
4. Os índices estão como `v@i` / `v@(expr)` e os campos como `p:c`?
5. As comparações usam `=` / `~=` e os lógicos `.e. .ou. .não.`, sem encadear `a < b < c`?
6. Toda condição é lógica e não há `/` guardado em inteiro (use `quociente`, `resto`, `inteiro_de` ou `arredonde`)?
7. O tipo com faixa está como `tipo Nota é real 0.0 até 10.0`, **sem `de`**?
8. Os limites das fileiras, o `pulando` e o `com N casas` são literais ou constantes `fixo em`? Quantidade lida usa
   `MAX` + contador + fatia `v@(1 até n)`?
9. Todas as receitas estão **acima** da primeira chamada, no nível do arquivo, e nenhuma usa uma global declarada abaixo dela?
10. Nenhuma receita altera um parâmetro sem `muda`? (Copie para uma local ou marque com `muda`.)
11. Os parâmetros fileira estão como `fileira de T` (sem faixa) e percorridos com `primeiro_indice` e `ultimo_indice`?
12. As receitas com `dá` têm `devolva valor` em todos os caminhos, os procedimentos não aparecem em expressões e o
    cabeçalho segue a ordem `usa`, `dá`, `exige`, `garante`?
13. Nenhum nome é palavra reservada ou nativa (`de`, `da`, `em`, `com`, `tipo`, `texto`, `resto`, `tamanho`, `raiz`...),
    e nenhum par de nomes difere só por maiúscula ou acento (`N` e `n`)?
14. As variáveis do `conte` não recebem valor, não são usadas fora do laço e os `conte` aninhados têm nomes diferentes?
15. Os `conte` que descem têm `pulando -1` (ou outro passo negativo)?
16. Todo nome é declarado **antes** do primeiro uso, os acumuladores ficam **fora** do laço e, dentro de blocos, valor
    novo é dado com `recebe`?
17. A leitura combina com a entrada: `pegue_real[]` quando os números podem ter casas decimais, a quantidade certa
    de leituras, e quantidade desconhecida lida com `durante .não. acabou[]`?
18. Os espaços da saída estão dentro dos textos de `mostre`, os reais têm as casas pedidas (`com N casas`) e nada
    tenta mostrar fileira ou ficha inteira? Não há texto além do que a tarefa pediu?
19. Os reais estão escritos como `0.5` e `10.0` (sem `.5`, sem `1e3`, sem vírgula decimal)?

Ao responder, entregue o programa inteiro num único bloco de código, sem texto dentro dele além de comentários `#`,
e diga em uma linha que entrada ele espera (por exemplo, "10 números separados por espaço ou quebra de linha").
