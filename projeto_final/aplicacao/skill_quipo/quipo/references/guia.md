# Guia da Quipo para LLM

Este guia basta para escrever programas Quipo que compilam de primeira. Todo bloco ` ```quipo ` aqui
foi compilado com o compilador real. Blocos ` ```text ` mostram entrada, saída ou código **errado**.

## 1. Regras de ouro

1. Quipo é uma linguagem em português para processamento de dados. Não existe `main`: as sentenças do arquivo rodam de cima para baixo.
2. **Uma sentença por linha.** Não existe `;`, e uma sentença não pode continuar na linha seguinte.
3. Blocos usam `<<` e `>>`. O `<<` fica **na mesma linha** do cabeçalho (`quando x > 0 <<`).
4. Declare com `nome é TIPO vale VALOR`, **uma variável por linha**. Atribua com `recebe`. O `=` só compara e o diferente é `~=`.
5. **Toda chamada usa colchetes**: `mostre[x]`, `f[a, b]`, `pegue_inteiro[]`. Nunca use parênteses para chamar.
6. Posição de fileira: `v@i`, `v@3`, `v@(i + 1)`. Campo de ficha: `p:nome`. Nunca escreva `v[i]` nem `p.nome`.
7. Os operadores lógicos ficam entre pontos (`.e.`, `.ou.`, `.nao.`) e os valores lógicos são `verdade` e `mentira`.
8. `/` sempre dá real. Para inteiros, use `quociente` e `resto` (não existe `%`). Real só vira inteiro com `inteiro_de[x]`.
9. Fileiras têm faixa fixa, `fileira 1 até 10 de real`, e os limites são literais ou constantes `fixo em`. Não há tamanho dinâmico.
10. `mostre[a, b]` cola os valores **sem espaço**, então os espaços entram no texto: `mostre["Total: ", t]`. Real sai com 2 casas.
11. **Declare antes de usar.** Um nome só existe da linha da sua declaração para baixo (usar antes dá
    `'x' é usado antes de ser declarado`). Uma variável declarada dentro de `<< >>` só existe naquele bloco.
12. Para **mudar** uma variável que já existe, use `recebe`. Escrever `x é inteiro vale ...` de novo dentro de um
    bloco cria **outra** `x` local que esconde a global (sem erro!) e some no `>>` (se `x` for local de um bloco de fora,
    dá erro `já foi declarado`). Uma declaração dentro de um laço é
    refeita a cada volta, então acumuladores (soma, contador, maior) são declarados **antes** do laço.

Ordem segura no arquivo: `tipo`, `ficha`, constantes e as globais que as receitas usam primeiro, depois as receitas
e depois o programa principal. Uma receita só enxerga (lê e altera com `recebe`) as globais declaradas **acima** dela
no texto; uma global declarada abaixo da receita dá erro mesmo que a chamada venha depois. Na dúvida, passe por parâmetro.

## 2. Referência rápida

### Declarações e tipos
```quipo
TAM é inteiro fixo em 5                  # constante: só literal (pode ter -), nunca expressão
tipo Nota é real de 0.0 até 10.0         # tipo com faixa (inteiro ou real), só no nível do arquivo
tipo Mes é inteiro de 1 até 12
ficha Aluno <<                           # registro, só no nível do arquivo, um campo por linha
    nome é texto
    nota é Nota
    provas é fileira 1 até 3 de real
>>
idade é inteiro vale 20                  # inteiro (32 bits)
altura é real vale 1.75                  # real: dígitos dos dois lados do ponto (0.5, 10.0)
nome é texto vale "Ana"
ativo é logico vale verdade              # lógico ou logico
contador é inteiro                       # sem vale: 0, 0.0, "", mentira ou o limite inferior da faixa
x é real vale 3                          # inteiro -> real é automático (3.00)
notas é fileira 1 até TAM de real        # posições 1..5, todas 0.0
horas é fileira 0 até 23 de inteiro
turma é fileira 1 até 30 de Aluno        # fileira de fichas
a é Aluno
notas@1 recebe 9.5
notas@(contador + 2) recebe 7.0          # índice que não é literal nem nome vai entre parênteses
a:nome recebe "Caio"
a:provas@2 recebe 8.0
turma@3:nota recebe 6.5
m é Mes vale 12
```
`vale` só é usado com tipo básico ou tipo com faixa. Fileiras e fichas não usam `vale`, não são atribuídas,
comparadas nem mostradas inteiras: trabalhe elemento a elemento. Não existe fileira de fileira nem ficha dentro de ficha.
Uma constante não serve de expressão em limites: `fileira 0 até N - 1` é erro, então declare outra constante.
Índice negativo: literal direto (`v@-3`), nome entre parênteses (`v@(-i)`). Índice real é erro.
Texto **não tem índice** (`s@1` e `s[1]` são erro), nem fatia, nem concatenação: só `comprimento[s]`, `=`, `~=`, `<`... e `mostre`.

### Operadores (do mais forte para o mais fraco)
| Nível | Operadores | Observação |
|---|---|---|
| 1 | `( )`, `f[..]`, `v@i`, `p:c` | |
| 2 | `^` | à direita: `2 ^ 3 ^ 2` = 512; inteiro^inteiro dá inteiro (expoente inteiro negativo para o programa: escreva `2.0 ^ -1`) |
| 3 | `-` unário | `-2 ^ 2` = -4 |
| 4 | `*` `/` `quociente` `resto` | `/` sempre dá real; `quociente`/`resto` só inteiros; `-7 quociente 2` = -3, `-7 resto 2` = -1 |
| 5 | `+` `-` | só números (não há concatenação de texto) |
| 6 | `<` `<=` `>` `>=` | número com número ou texto com texto (lógico não se ordena); **não encadeia** (`a < b < c` é erro) |
| 7 | `=` `~=` | mesmo tipo básico (inteiro com real vale); não encadeia |
| 8 | `.nao.` (ou `.não.`) | pega a comparação inteira: `.nao. a > b` é `.nao. (a > b)`; depois de `=`, `<` etc. exige parênteses: `a = (.nao. b)` |
| 9 | `.e.` | curto-circuito |
| 10 | `.ou.` | curto-circuito |

Condições precisam ser lógicas (`quando n` é erro; escreva `quando n ~= 0`). Para testar se é par: `n resto 2 = 0`.

### Sentenças
```quipo
x é inteiro vale 5
quando x > 10 <<
    mostre["grande"]
>> contrario quando x > 3 <<
    mostre["médio"]
>> contrario <<
    mostre["pequeno"]
>>
quando x > 0 << mostre["positivo"] >>
conte i em 1 até 5 <<
    exiba[i, " "]
>>
mostre[]
conte i em 10 até 1 pulando -3 <<
    exiba[i, " "]
>>
mostre[]
durante x > 0 <<
    x recebe x - 2
    quando x = 1 << basta >>
>>
mostre[x]
```
Regras do `conte`: os limites são inteiros (real é erro, use `inteiro_de`) e calculados uma vez; inclui os dois extremos;
`pulando` só aceita um literal inteiro diferente de zero (nem constante, nem expressão), com `-` para descer.
**Para contar para trás é obrigatório `pulando -1`**: `conte i em 10 até 1` sem `pulando` não executa nenhuma vez (e não dá erro).
A variável do `conte` é criada pelo laço (não a declare antes), é inteira, só existe dentro dele
e não pode receber valor. Um `conte` dentro de outro precisa de outro nome; dois `conte` seguidos podem repetir o nome.
`basta` sai só do laço mais interno e só vale dentro de `durante`/`conte`.
O `contrario` pode vir na mesma linha do `>>` ou na linha seguinte.
Não existem `continue`, `faça-enquanto` nem `switch`. Num bloco de uma linha cabe só **uma** sentença.

### Receitas (funções)
Ordem fixa do cabeçalho: `receita NOME usa p1 é T1, p2 é T2 dá TIPO exige CONDIÇÃO <<`, e cada parte é opcional.
```quipo
N é inteiro fixo em 4
receita dobro usa n é inteiro dá inteiro <<
    devolva n * 2
>>
receita raiz_segura usa x é real dá real exige x >= 0.0 <<
    devolva raiz[x]
>>
receita linha <<
    mostre["----"]
>>
receita zera usa v é fileira 1 até N de inteiro <<
    conte i em 1 até N << v@i recebe 0 >>
>>
w é fileira 1 até N de inteiro
zera[w]
linha[]
mostre[dobro[21], " ", raiz_segura[2.25]]
```
Uma receita sem `dá` é um procedimento: chame-o como sentença (`linha[]`), nunca o use dentro de expressão, e nele
`devolva` vem sozinho (sem valor). Numa receita com `dá`, todo `devolva` tem valor e precisa existir pelo menos um.
`devolva` fora de receita é erro. Receita sem parâmetros: sem `usa` e sem parênteses (`receita f dá inteiro <<`), chamada `f[]`.
O `devolva` devolve só tipo básico ou tipo com faixa (`dá fileira ...` e `dá Ficha` são erro), então para devolver vários
valores preencha uma fileira ou ficha recebida.
Os parâmetros básicos passam por valor (inteiro é aceito em parâmetro real, real em parâmetro inteiro é erro).
Fileiras e fichas passam **por referência** e devem ter **a mesma faixa e o mesmo tipo de elemento** (use a mesma constante,
como `N`; `fileira de Nota` não entra em `fileira de real`). O argumento por referência precisa ser uma variável, posição ou campo.
Receitas podem ser chamadas antes da linha em que aparecem e podem ser recursivas. Uma receita não pode ter o nome de uma
variável. Se o `exige` falhar, o programa para com erro de execução (ele não desvia o fluxo).

### Funções nativas
| Nativa | Assinatura | Exemplo |
|---|---|---|
| `mostre[a, ...]` | escreve os valores colados e pula linha; `mostre[]` só pula linha | `mostre["n = ", n]` |
| `exiba[a, ...]` | igual a `mostre`, mas sem pular linha | `exiba[v@i, " "]` |
| `pegue_inteiro[]` | → inteiro (pula espaços e quebras de linha) | `n é inteiro vale pegue_inteiro[]` |
| `pegue_real[]` | → real (aceita `7` e `7.5`) | `x é real vale pegue_real[]` |
| `pegue_texto[]` | → texto: **uma palavra** | `nome é texto vale pegue_texto[]` |
| `acabou[]` | → logico: verdade se só restam espaços | `durante .nao. acabou[] <<` |
| `soma_de[v]` `produto_de[v]` `maior_de[v]` `menor_de[v]` | fileira de inteiro → inteiro; de real → real | `soma_de[v]` |
| `media_de[v]` | fileira numérica → real | `media_de[notas]` |
| `tamanho[v]` `primeiro_indice[v]` `ultimo_indice[v]` | fileira → inteiro | `conte i em primeiro_indice[v] até ultimo_indice[v] <<` |
| `comprimento[t]` | texto → inteiro (bytes UTF-8: `"Olá"` dá 4) | |
| `raiz[x]` | número → real | `raiz[16]` dá 4.00 |
| `absoluto[x]` | mantém o tipo | `absoluto[-3]` dá 3 |
| `inteiro_de[x]` | real → inteiro (descarta a parte decimal) | `inteiro_de[3.9]` dá 3 |

As reduções percorrem a fileira **inteira** e aceitam fileira de inteiro, real ou tipo com faixa (não de texto nem de lógico).
Aceitam também uma fileira que é campo (`media_de[a:provas]`, `media_de[turma@i:provas]`). Para somar um campo de uma
fileira de fichas use um laço: `turma:nota` não existe.
Depois do fim da entrada, a leitura devolve 0, 0.0 ou `""`. Ler algo que não é número (por exemplo `3,5`) para o programa
com `entrada inválida`, e `pegue_inteiro[]` diante de `7.5` também. **Se o enunciado diz "números" sem garantir que são
inteiros, leia com `pegue_real[]`** (aceita `7` e `7.5`) e guarde em `real`.
Não há nativas além destas (nada de `max`, `min`, `len`, `leia`, `escreva`, `print`): o resto se escreve com laços e receitas.

### Formato da saída (conferido executando)
```quipo
mostre[7, 2.5, "a", verdade, 7 / 2]
mostre["x = ", 1, " y = ", mentira]
mostre[3.14159 com 3 casas, " ", 5 com 1 casa, " ", 2.5 com 0 casas, " ", 2.0 com 1 casa]
mostre[]
exiba["sem "]
exiba["quebra"]
mostre[]
```
Saída:
```text
72.50averdade3.50
x = 1 y = mentira
3.142 5.0 2 2.0

sem quebra
```
O inteiro sai sem casas e o real com 2 casas, arredondado como no `printf`. Com `com N casas` (ou `com 1 casa`), N é um **literal** de 0 a 10
e o inteiro sai como real. `com` só vale em argumento numérico de `mostre`/`exiba`. O lógico sai como `verdade`/`mentira`.
Os textos aceitam `\n`, `\t`, `\"` e `\\`.

### Nomes proibidos
Palavras reservadas: `inteiro real texto logico lógico fileira ficha tipo é eh vale fixo em de até ate recebe quando contrario
contrário durante conte pulando basta receita usa dá da exige devolva com casas casa verdade mentira quociente resto`.
As 18 nativas também não podem ser nomes (nem de variável, nem de receita, nem de parâmetro). Cuidado com **`de`, `da`, `em`, `com`, `casa`, `tipo`, `texto`, `resto`, `tamanho`, `acabou`**. Por outro lado, `soma`,
`media`, `maior`, `menor`, `total`, `valor`, `nome` e `e` são nomes livres. Maiúsculas contam (`Quando` é um nome comum).

## 3. NÃO escreva → escreva

| NÃO escreva (Python/C/Java/Portugol) | Escreva em Quipo |
|---|---|
| `print(x)`, `printf(...)`, `mostre(x)` | `mostre[x]` |
| `print(x, end="")` | `exiba[x]` |
| `print("x =", x)` (espaço automático) | `mostre["x = ", x]` |
| `"total: " + n`, `f"{x:.2f}"`, `round(x, 1)` | `mostre["total: ", n]`, `mostre[x com 1 casa]` |
| `x = 5`, `x := 5`, `x <- 5` | `x recebe 5` |
| `int y = 5;`, `y: inteiro`, `y é inteiro = 5` | `y é inteiro vale 5` |
| `a, b é inteiro`, `a é inteiro, b é inteiro` | uma declaração por linha |
| `x += 1`, `x++` | `x recebe x + 1` |
| `==`, `!=`, `<>` | `=`, `~=` |
| `&&`, `and`, `e`, `\|\|`, `or`, `!c`, `not c` | `.e.`, `.ou.`, `.nao. c` |
| `true`, `False` | `verdade`, `mentira` |
| `if x > 0:`, `if (x > 0) {`, `se ... entao ... fimse` | `quando x > 0 <<` ... `>>` |
| `<<` na linha de baixo do `quando` | `<<` na mesma linha |
| `else`, `senao`, `elif` | `>> contrario <<`, `>> contrario quando c <<` |
| `for k in range(10)`, `for (k=0;k<10;k++)`, `para k de 1 ate 10` | `conte k em 0 até 9 <<` (ou `1 até 10`) |
| `conte k de 1 até 10`, `conte k em 1..10` | `conte k em 1 até 10 <<` |
| `conte k em 10 até 1 <<` (querendo descer) | `conte k em 10 até 1 pulando -1 <<` |
| `range(0, 10, 2)`, `pulando passo` (variável ou constante) | `conte k em 0 até 9 pulando 2 <<` |
| `while c:`, `enquanto c` | `durante c <<` |
| `break` / `continue` | `basta` / não existe: use `quando` |
| `def g(n):`, `receita g(n é inteiro)`, `usa n: inteiro` | `receita g usa n é inteiro dá inteiro <<` |
| `receita g() dá inteiro`, `usa a é inteiro usa b é real` | `receita g dá inteiro <<`, `usa a é inteiro, b é real` |
| `... exige C dá T <<` | `... dá T exige C <<` |
| `return n`, `retorne n` | `devolva n` |
| `f(2)` | `f[2]` |
| `v[i]`, `v@i+1` (querendo a posição i+1) | `v@i`, `v@(i + 1)` |
| `p.campo` | `p:campo` |
| `s[0]`, `s@1`, `s + "!"` (s texto) | não existe: texto não tem índice nem concatenação |
| `soma é real vale soma + x` dentro do laço | `soma recebe soma + x` (declarada uma vez, antes do laço) |
| `pegue_inteiro[]` para "números" quaisquer | `pegue_real[]` (aceita `7` e `7.5`) |
| `{ }`, `end`, `fimse`, `;` | `<< >>` e uma sentença por linha |
| `input()`, `leia[]`, `scanf` | `pegue_inteiro[]`, `pegue_real[]`, `pegue_texto[]` |
| `int(r)`, `y é inteiro vale r` (r real) | `inteiro_de[r]` |
| `float(x)` | nada: `y é real vale x` converte |
| `len(v)`, `len(s)` | `tamanho[v]`, `comprimento[s]` |
| `sum(v)`, `max(v)`, `min(v)` | `soma_de[v]`, `maior_de[v]`, `menor_de[v]`, `media_de[v]` |
| `max(a, b)` | `quando` comparando os dois |
| `sqrt(x)`, `abs(x)`, `x ** 2` | `raiz[x]`, `absoluto[x]`, `x ^ 2` |
| `x % 2`, `x // 2`, `y é inteiro vale x / 2` | `x resto 2`, `x quociente 2` |
| `int w[10];`, `fileira 10 de inteiro` | `w é fileira 1 até 10 de inteiro` |
| `fileira 1 até x` (x variável), `0 até N - 1` | limites literais ou constantes `fixo em` |
| `mostre[v]` (fileira inteira) | laço com `exiba[v@k, " "]` |
| `1.5e3`, `.5`, `3,14` | `1500.0`, `0.5`, `3.14` |
| `mostre["a",` quebrando a linha | tudo numa linha só |
| `da`, `tamanho` ou `resto` como nome de variável | `dia`, `tam`, `sobra` |

## 4. Receitas prontas (padrões)

Ler N valores numa fileira, percorrê-la de trás para frente e contar com condição:
```quipo
N é inteiro fixo em 6
v é fileira 1 até N de real
conte i em 1 até N <<
    v@i recebe pegue_real[]
>>
exiba["Ao contrário:"]
conte i em N até 1 pulando -1 <<
    exiba[" ", v@i]
>>
mostre[]
acima é inteiro vale 0
conte i em primeiro_indice[v] até ultimo_indice[v] <<
    quando v@i > 5.0 << acima recebe acima + 1 >>
>>
mostre["Acima de 5: ", acima, " de ", tamanho[v]]
```
Entrada:
```text
4 7.5 5 9 1.25 6
```
Saída:
```text
Ao contrário: 6.00 1.25 9.00 5.00 7.50 4.00
Acima de 5: 3 de 6
```

Ler até o fim da entrada (quantidade desconhecida) guardando no máximo `MAX` valores:
```quipo
MAX é inteiro fixo em 100
dados é fileira 1 até MAX de inteiro
n é inteiro vale 0
durante .nao. acabou[] .e. n < MAX <<
    n recebe n + 1
    dados@n recebe pegue_inteiro[]
>>
pares é inteiro vale 0
conte i em 1 até n <<
    quando dados@i resto 2 = 0 << pares recebe pares + 1 >>
>>
mostre["lidos: ", n, ", pares: ", pares]
```
Atenção: as reduções (`soma_de`, `media_de`, ...) percorrem a fileira **inteira**, inclusive as posições não lidas (que valem 0).
Se só `n` posições foram preenchidas, acumule num laço `conte i em 1 até n`.

Contagem por valor (fileira com índices de 0 até 10), lendo até a entrada acabar ou aparecer um negativo:
```quipo
freq é fileira 0 até 10 de inteiro
fora é inteiro vale 0
durante .nao. acabou[] <<
    nota é inteiro vale pegue_inteiro[]
    quando nota < 0 << basta >>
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
Use sempre `durante .nao. acabou[]` (com ou sem sentinela): um `durante verdade` que espera um negativo vira laço
infinito se a entrada acabar antes, porque depois do fim a leitura devolve 0.

Ficha, fileira de fichas e receita que recebe ficha:
```quipo
ficha Produto <<
    nome é texto
    preco é real
    qtd é inteiro
>>
receita valor_total usa p é Produto dá real <<
    devolva p:preco * p:qtd
>>
estoque é fileira 1 até 3 de Produto
conte i em 1 até 3 <<
    estoque@i:nome recebe pegue_texto[]
    estoque@i:preco recebe pegue_real[]
    estoque@i:qtd recebe pegue_inteiro[]
    mostre[estoque@i:nome, ": ", valor_total[estoque@i]]
>>
```

Receita recursiva e troca de dois elementos:
```quipo
N é inteiro fixo em 3
receita fatorial usa n é inteiro dá inteiro exige n >= 0 <<
    quando n <= 1 << devolva 1 >>
    devolva n * fatorial[n - 1]
>>
receita troca usa v é fileira 1 até N de inteiro, a é inteiro, b é inteiro <<
    t é inteiro vale v@a
    v@a recebe v@b
    v@b recebe t
>>
w é fileira 1 até N de inteiro
w@1 recebe 10
w@3 recebe 30
troca[w, 1, 3]
mostre[fatorial[5], " ", w@1, " ", w@3]
```

## 5. Programas completos

### Boletim com fichas
```quipo
# Boletim: lê nome e 3 notas de cada aluno; mostra média e situação
N é inteiro fixo em 4
ficha Aluno <<
    nome é texto
    notas é fileira 1 até 3 de real
    media é real
>>

receita situacao usa m é real dá texto <<
    quando m >= 7.0 <<
        devolva "aprovado"
    >> contrario quando m >= 4.0 <<
        devolva "recuperação"
    >>
    devolva "reprovado"
>>

turma é fileira 1 até N de Aluno
conte i em 1 até N <<
    turma@i:nome recebe pegue_texto[]
    conte k em 1 até 3 <<
        turma@i:notas@k recebe pegue_real[]
    >>
    turma@i:media recebe media_de[turma@i:notas]
>>
aprovados é inteiro vale 0
conte i em 1 até N <<
    s é texto vale situacao[turma@i:media]
    mostre[turma@i:nome, ": ", turma@i:media com 1 casa, " (", s, ")"]
    quando s = "aprovado" << aprovados recebe aprovados + 1 >>
>>
mostre["Aprovados: ", aprovados, " de ", N]
```
Entrada:
```text
Ana 8 7.5 9
Bruno 5 4 6.5
Caio 2 3.5 1
Duda 10 6 7
```
Saída:
```text
Ana: 8.2 (aprovado)
Bruno: 5.2 (recuperação)
Caio: 2.2 (reprovado)
Duda: 7.7 (aprovado)
Aprovados: 2 de 4
```

### Caixa: lê até a entrada acabar
```quipo
# Caixa: lê pares "produto valor" até a entrada acabar
total é real vale 0.0
qtd é inteiro vale 0
acima é inteiro vale 0
maior_valor é real vale 0.0
maior_nome é texto vale ""
durante .nao. acabou[] <<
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
tipo Celsius é real de -50.0 até 60.0
DIAS é inteiro fixo em 7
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
```

### Ordenação e busca com receitas
```quipo
N é inteiro fixo em 8

receita troca usa v é fileira 1 até N de inteiro, a é inteiro, b é inteiro <<
    t é inteiro vale v@a
    v@a recebe v@b
    v@b recebe t
>>

receita ordena usa v é fileira 1 até N de inteiro <<
    conte i em 1 até N - 1 <<
        conte j em 1 até N - i <<
            quando v@j > v@(j + 1) << troca[v, j, j + 1] >>
        >>
    >>
>>

receita posicao usa v é fileira 1 até N de inteiro, x é inteiro dá inteiro <<
    conte i em 1 até N <<
        quando v@i = x << devolva i >>
    >>
    devolva 0
>>

cod é fileira 1 até N de inteiro
conte i em 1 até N << cod@i recebe pegue_inteiro[] >>
ordena[cod]
exiba[cod@1]
conte i em 2 até N << exiba[", ", cod@i] >>
mostre[]
durante .nao. acabou[] <<
    x é inteiro vale pegue_inteiro[]
    p é inteiro vale posicao[cod, x]
    quando p = 0 <<
        mostre[x, ": não encontrado"]
    >> contrario <<
        mostre[x, ": posição ", p]
    >>
>>
```
Entrada:
```text
42 7 19 88 3 56 21 10
19 5 88
```
Saída:
```text
3, 7, 10, 19, 21, 42, 56, 88
19: posição 4
5: não encontrado
88: posição 8
```

### Receitas recursivas, `exige` e receita lógica
```quipo
receita mdc usa a é inteiro, b é inteiro dá inteiro exige a >= 0 .e. b >= 0 <<
    quando b = 0 << devolva a >>
    devolva mdc[b, a resto b]
>>

receita eh_primo usa n é inteiro dá logico <<
    quando n < 2 << devolva mentira >>
    d é inteiro vale 2
    durante d * d <= n <<
        quando n resto d = 0 << devolva mentira >>
        d recebe d + 1
    >>
    devolva verdade
>>

receita potencia usa base é real, exp é inteiro dá real exige exp >= 0 <<
    quando exp = 0 << devolva 1.0 >>
    devolva base * potencia[base, exp - 1]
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
```

## 6. Erros de compilação frequentes (mensagem real → correção)

O formato é `Erro <léxico|sintático|semântico> na linha N: <mensagem>`. As fases rodam em ordem e param na primeira que
achar erro: havendo erro léxico, só os léxicos aparecem (todos); senão, só o **primeiro** erro sintático; senão, todos os semânticos.
Por isso, depois de corrigir um erro podem aparecer outros.

| Mensagem | Correção |
|---|---|
| `para atribuir use 'recebe' (o '=' só compara)` | `x recebe 5`; na declaração, `vale` |
| `chamadas usam colchetes: escreva mostre[...]` | `mostre[x]`, `f[a]` |
| `posição de fileira usa '@': escreva v@índice recebe ...` | `v@i` |
| `o operador lógico se escreve '.e.'` | `.e.` `.ou.` `.nao.` |
| `'==' não existe na Quipo: use '=' para comparar` | `=` (e `~=` no lugar de `!=`) |
| `'%' não existe na Quipo: use 'resto'` | `x resto 2` |
| `';' não existe na Quipo: escreva uma sentença por linha` | tire o `;` |
| `'!=' não existe na Quipo: use '~=' para 'diferente'` | `~=` (o mesmo vale para `&&`, `\|\|`, `{`, `}`, `..`, `:=`) |
| `'if' não existe na Quipo: use 'quando'` | idem para `else`/`senao` (`contrario`), `for` (`conte`), `enquanto` (`durante`), `return` (`devolva`), `int` (`inteiro`) |
| `comparações não se encadeiam: escreva, por exemplo, a <= b .e. b <= c` | separe com `.e.` |
| `sentença incompleta` | a sentença foi quebrada em duas linhas ou o `<<` ficou na linha de baixo |
| `sentença incompleta: para chamar uma receita escreva continue[...]` | uma palavra solta na linha: `continue` não existe, e chamada sempre tem `[ ]` |
| `símbolo inesperado '+'` | em geral `x += 1`, `x++`, `v@i+1 recebe ...` ou expressão em limite, constante ou `pulando` |
| `o 'conte' se escreve: conte i em INÍCIO até FIM << ... >>` | `em` (não `de`, `=`, `a`) e `até` |
| `os parâmetros vêm depois de 'usa', sem parênteses: receita f usa NOME é TIPO, NOME é TIPO dá TIPO << ... >>` | `receita f usa n é inteiro dá inteiro <<` |
| `receita sem parâmetros não leva parênteses: escreva receita f << ... >> ou receita f dá TIPO << ... >>` | tire o `()` |
| `os parâmetros vêm num só 'usa', separados por vírgula: usa a é inteiro, b é inteiro` | um `usa` só |
| `'contrario' precisa vir logo depois do bloco de um 'quando': quando CONDIÇÃO << ... >> contrario << ... >>` | nada entre o `>>` do `quando` e o `contrario` |
| `falta o bloco << ... >> do 'quando' antes do 'contrario'` | `quando c << ... >> contrario << ... >>` |
| `fim do programa inesperado: o bloco aberto com '<<' na linha 2 não foi fechado com '>>'` | feche cada `<<` |
| `'resto' é palavra reservada e não pode ser usada como nome` | troque o nome (`sobra`) |
| `'tamanho' é uma função nativa e não pode ser redeclarada` | troque o nome (`tam`) |
| `'x' é inteiro, mas o valor é real` | `/` dá real: use `quociente`, `inteiro_de[...]` ou declare `real` |
| `'totl' não foi declarado` | declare antes de usar e confira a grafia (ou a variável é local de outro bloco) |
| `'x' é usado antes de ser declarado (linha 2)` | mova a declaração para cima do primeiro uso |
| `'s' não é uma fileira (é texto)` | texto não tem índice |
| `'K' é uma constante e não pode receber valor` | use uma variável (`vale`) se o valor muda |
| `'true' não foi declarado: na Quipo use 'verdade'` | `verdade` / `mentira` |
| `a receita 'len' não foi declarada` | use a nativa certa (`tamanho`, `comprimento`, ...) |
| `'+' exige números, mas recebeu texto e inteiro` | não há concatenação: `mostre["a", n]` |
| `'quociente' exige dois inteiros, mas recebeu real e inteiro` | use `/` com reais ou converta com `inteiro_de` |
| `a condição de 'quando' precisa ser lógica, mas é inteiro` | compare: `quando n ~= 0` |
| `os limites do 'conte' precisam ser inteiros, mas um é real (use inteiro_de)` | `inteiro_de[...]` ou `quociente` |
| `'i' é a variável do 'conte' e não pode receber valor` | use `durante` com uma variável própria |
| `'i' não foi declarado` (depois do laço) | a variável do `conte` só existe dentro dele |
| `'i' já foi declarado neste trecho (linha 1)` | um `conte` interno precisa de outro nome, e uma local não pode repetir um parâmetro |
| `'basta' só pode ser usado dentro de 'durante' ou 'conte'` | use `basta` só dentro de um laço |
| `o limite 'n' precisa ser uma constante declarada com 'fixo em'` | `MAX é inteiro fixo em 100` + contador |
| `índice 6 fora da faixa 1 até 5 da fileira 'v'` | respeite a faixa declarada |
| `'mostre' só escreve valores básicos, não fileira 1 até 3 de inteiro` | mostre elemento a elemento |
| `'com ... casas' só se aplica a números, não a texto` | tire o `com` |
| `a receita 'g' dá inteiro mas não tem nenhum 'devolva'` | inclua `devolva valor` |
| `a receita 'z' não tem 'dá', então 'devolva' não pode ter valor` | acrescente `dá TIPO` ou use `devolva` sozinho |
| `o parâmetro 'n' de 'z' é inteiro, mas o valor é real` | declare o parâmetro `real` ou converta com `inteiro_de` |
| `o passo do 'conte' não pode ser zero` | `pulando 1` ou `pulando -1` |
| `'g' não devolve valor e não pode ser usada numa expressão` | dê `dá TIPO` à receita ou chame-a como sentença |
| `a receita 'g' espera 1 argumento(s), mas recebeu 2` | acerte o número de argumentos |
| `o argumento 1 de 'g' precisa ser fileira 1 até 5 de inteiro, mas é fileira 1 até 3 de inteiro` | use a mesma constante de faixa nos dois lugares |
| `'t' só é declarada na linha 4; uma receita só enxerga as globais declaradas antes dela` | mova a global para cima ou passe-a por parâmetro |
| `a ordem do cabeçalho é: receita f usa PARÂMETROS dá TIPO exige CONDIÇÃO << ... >> (cada parte é opcional, mas vem nessa ordem)` | reordene o cabeçalho |
| `'receita' só pode ser declarada no nível do arquivo, fora de qualquer << >>` | vale também para `ficha` e `tipo` |
| `atribua elemento a elemento ou campo a campo` | não atribua fileira nem ficha inteira |

## 7. Checklist antes de responder

1. Cada sentença está numa linha só, sem `;`, sem `{ }`, e todo `<<` aberto na linha do cabeçalho foi fechado com `>>`?
2. Toda declaração é `nome é TIPO [vale ...]`, uma por linha, e todas as atribuições usam `recebe`?
3. Todas as chamadas, inclusive `mostre[]`, `pegue_inteiro[]` e as receitas, usam colchetes?
4. Os índices estão como `v@i` / `v@(expr)` e os campos como `p:c`?
5. As comparações usam `=` / `~=` e os lógicos `.e. .ou. .nao.`, sem encadear `a < b < c`?
6. Toda condição é lógica e não há `/` atribuído a inteiro (use `quociente`/`resto`/`inteiro_de`)?
7. Os limites das fileiras e o `pulando` são literais ou constantes `fixo em`? O tamanho variável é tratado com `MAX` + contador?
8. As fileiras passadas a receitas têm exatamente a mesma faixa do parâmetro?
9. `tipo`, `ficha` e `receita` estão no nível do arquivo, e nenhuma receita usa uma global declarada abaixo dela?
10. As receitas com `dá` têm `devolva valor`, os procedimentos não aparecem em expressões e o cabeçalho segue a ordem `usa`, `dá`, `exige`?
11. Nenhum nome é palavra reservada ou nativa (`de`, `da`, `em`, `com`, `tipo`, `texto`, `resto`, `tamanho`...)?
12. As variáveis do `conte` não recebem valor, não são usadas fora do laço e os `conte` aninhados têm nomes diferentes?
13. Os espaços da saída estão dentro dos textos de `mostre`, os reais estão com as casas desejadas (`com N casas`) e nada tenta mostrar fileira ou ficha inteira?
14. Os reais estão escritos como `0.5` e `10.0` (sem `.5`, sem `1e3`, sem vírgula decimal)?
15. Todo nome é declarado **antes** do primeiro uso, os acumuladores ficam **fora** do laço e, dentro de blocos, valor
    novo é dado com `recebe` (não com outra declaração do mesmo nome)?
16. Os `conte` que descem têm `pulando -1` (ou outro passo negativo)?
17. A leitura combina com a entrada: `pegue_real[]` quando os números podem ter casas decimais, e quantidade
    desconhecida lida com `durante .nao. acabou[]`?

Ao responder, entregue o programa inteiro num único bloco de código, sem texto dentro dele além de comentários `#`,
e diga em uma linha que entrada ele espera (por exemplo, "10 números separados por espaço ou quebra de linha").
