# Quipo: regras léxicas, sintáticas e semânticas

Este documento atende ao item 3.2(a) do enunciado. As regras léxicas e sintáticas estão escritas para o ANTLR 4 em `gramatica/QuipoLexer.g4` e `gramatica/QuipoParser.g4`. A partir delas, o ANTLR gera o analisador léxico e o sintático (pasta `gerado/`). As regras semânticas estão em `fase3_semantica.py`.

Antes da análise, o código-fonte é normalizado para Unicode NFC.

---

## 1. Regras léxicas (`QuipoLexer.g4`, `fase1_lexica.py`)

O analisador léxico escolhe sempre o **lexema mais longo**. Entre lexemas do mesmo tamanho, vence a regra escrita primeiro. Por isso as palavras reservadas vêm antes de `ID` (`conte` é palavra reservada, `contador` é nome) e `<=` vence `<`.

**Palavras reservadas não distinguem acento nem maiúscula.** Isso fica na própria gramática: cada letra é um fragmento que aceita as variantes (`fragment A_ : [aAáàâãäÁÀÂÃÄ]`). Assim, `até`, `ATE` e `ate` são o mesmo token. A exceção é `é`: sem acento, ela se escreve `eh`, porque `e` é um nome livre. Os nomes (`ID`) são comparados sem acento e sem maiúscula na análise semântica (`Média` = `media`).

| Token | Padrão | Exemplos |
|---|---|---|
| Palavras reservadas | `inteiro real texto lógico fileira ficha tipo é/eh vale fixo em de até recebe quando contrário conforme sendo durante conte pulando basta receita usa muda dá exige garante devolva devolvido com casas casa verdade mentira quociente resto` | `quando`, `ATÉ` |
| `ID` | `[letra _] [letra dígito _]*`, com letras acentuadas | `média`, `total_1` |
| `INT_LIT` | `[0-9]+` | `42` |
| `REAL_LIT` | `[0-9]+ . [0-9]+` (dígitos dos dois lados do ponto) | `3.14` |
| `TEXTO_LIT` | `"` ... `"` numa linha, com os escapes `\n \t \" \\` | `"Olá\n"` |
| Lógicos | `.e.` `.ou.` `.não.` (também `.nao.`) | |
| Operadores | `+ - * / ^ = ~= < <= > >=` | |
| Delimitadores | `<< >> [ ] ( ) , @ :` | |
| `NL` | quebra de linha: encerra a sentença | |
| Ignorados | espaços, tabulações e comentários de `#` até o fim da linha | |

### Erros léxicos (todos são informados, com a linha)

A gramática tem tokens que existem só para reconhecer formas de outras linguagens e dar a sugestão certa:

| Situação | Mensagem |
|---|---|
| `== != <> && \|\| ! { } ; := % ..` | `'&&' não existe na Quipo; use .e.` |
| Número com expoente (`1e-6`) | `'1e-6' não existe; escreva o real por extenso (0.000001)` |
| Texto sem aspas de fechamento ou com escape inválido | `texto com escape inválido ou sem aspas de fechamento` |
| Lógico desconhecido (`.and.`, `.not.`) | `'.and.' não existe; os lógicos são .e. .ou. .não.` |
| Caractere que não pertence à linguagem | `caractere inválido '§'` |

---

## 2. Regras sintáticas (`QuipoParser.g4`, `fase2_sintatica.py`)

A gramática é a do Apêndice A da especificação:

```
programa     → NL* ( item ( NL+ item )* )? NL* EOF
item         → declTipo | declFicha | declReceita | sentenca
declTipo     → 'tipo' ID 'é' ( 'inteiro' | 'real' ) expr 'até' expr
declFicha    → 'ficha' ID NL* '<<' NL* campo ( NL+ campo )* NL* '>>'
declReceita  → 'receita' ID ( 'usa' param ( ',' param )* )? ( 'dá' tipoBase )?
               ( 'exige' expr )? ( 'garante' expr )? NL* bloco
param        → 'muda'? ID 'é' ( tipo | 'fileira' 'de' tipoBase )
bloco        → '<<' NL* ( sentenca ( NL+ sentenca )* )? NL* '>>'
sentenca     → declaracao | atribuicao | chamada | condicional | conforme
             | durante | conte | interrupcao | retorno
declaracao   → ID 'é' tipo ( 'vale' expr | 'fixo' 'em' expr )?
tipo         → tipoBase | 'fileira' expr 'até' expr 'de' tipoBase
atribuicao   → alvo 'recebe' expr
alvo         → ID seletor*
seletor      → '@' ( INT | ID | '-' INT | '-' ID | '(' expr ( 'até' expr )? ')' ) | ':' ID
condicional  → 'quando' expr NL* bloco ( NL* 'contrário' NL* ( condicional | bloco ) )?
conforme     → 'conforme' expr NL* '<<' NL* ramo ( NL+ ramo )* ( NL* 'contrário' NL* bloco )? NL* '>>'
ramo         → 'sendo' opcao ( ',' opcao )* NL* bloco
durante      → 'durante' expr NL* bloco
conte        → 'conte' ID 'em' expr 'até' expr ( 'pulando' expr )? NL* bloco
interrupcao  → 'basta' ( 'quando' expr )?
retorno      → 'devolva' expr?
chamada      → ID '[' ( argumento ( ',' argumento )* )? ']'
argumento    → expr ( 'com' expr ( 'casas' | 'casa' ) )?
```

**A precedência está na cadeia de regras das expressões.** Cada nível da tabela do item II é uma regra, e cada regra chama a do nível seguinte:

```
expr → ou → e → nao → igualdade → relacional → aditiva → mult → unaria → potencia → posfixa → primaria
```

| Regra | Operadores | Detalhe |
|---|---|---|
| `ou`, `e` | `.ou.`, `.e.` | `( op x )*`: associativos à esquerda |
| `nao` | `.não.` | recursiva à direita; fica abaixo das comparações |
| `igualdade`, `relacional` | `= ~=`, `< <= > >=` | `( op x )?`: não associativos, por isso `a < b < c` é erro de sintaxe |
| `aditiva`, `mult` | `+ -`, `* / quociente resto` | associativos à esquerda |
| `unaria` | `-` | recursiva; fica abaixo da potência, então `-2 ^ 2` = −4 |
| `potencia` | `^` | `posfixa ( '^' unaria )?`: associativa à direita (`2 ^ 3 ^ 2` = 512) |
| `posfixa` | `v@i`, `p:c`, `f[...]` | seletores aplicados da esquerda para a direita |

### Erros sintáticos

A análise para no **primeiro** erro sintático: depois dele a árvore fica incompleta, e os erros seguintes seriam ruído. `fase2_sintatica.py` olha o token que falhou e os vizinhos e troca a mensagem do ANTLR por uma dica:

| Situação | Mensagem |
|---|---|
| `x = 5` | `'=' só compara; a atribuição é feita com recebe (x recebe 5)` |
| `if`, `while`, `print`, `return`, `true`... | `'if' não existe; use quando c << ... >>` |
| `a > 0 e b > 0` | `'e' não é operador; para a conjunção use .e.` |
| `mostre(x)`, `f(x)` | `'(' inesperado: chamadas usam colchetes, como mostre[x]` |
| `v[1] recebe 2` | `não se atribui a uma chamada; posição de fileira usa @: v@1 recebe ...` |
| `a < b < c` | `'<' inesperado: comparações não se encadeiam; use a < b .e. b < c` |
| bloco sem `>>` | `o programa terminou antes do esperado: o bloco aberto com '<<' na linha 3 não foi fechado com '>>'` |
| `contrario` solto | `'contrario' precisa vir logo depois do bloco de um 'quando'` |
| `conte i de 1 até 10` | `o 'conte' se escreve: conte i em INÍCIO até FIM << ... >>` |
| `receita f(x é inteiro)` | `os parâmetros vêm depois de 'usa', sem parênteses` |
| `receita f dá real usa ...` | `a ordem do cabeçalho é: receita f usa PARÂMETROS dá TIPO exige ... garante ...` |
| `receita` dentro de bloco | `'receita' só pode ser declarada no nível do arquivo` |
| `resto é inteiro` | `'resto' é palavra reservada e não pode ser usada como nome` |

---

## 3. Regras semânticas (`fase3_semantica.py`)

A análise semântica percorre a árvore uma vez, de cima para baixo, e **anota** cada nó para a geração de código: `ctx.t` (tipo), `ctx.est` (valor estático, se houver), `ctx.sim` (símbolo). Ela não para no primeiro erro: junta todos e os mostra em ordem de linha. Uma expressão que já deu erro recebe o tipo especial `ERRO`, que não gera novos erros (evita erros em cascata).

### Declarações e escopo (`declara`, `procura`, `bloco`)

- Tudo é declarado antes de ser usado: tipos, fichas, constantes, variáveis e receitas. Uma receita pode chamar a si mesma.
- Três espaços de nomes: (1) variáveis, constantes e receitas; (2) tipos com faixa e fichas; (3) os campos de cada ficha.
- Nomes são comparados sem acento e sem maiúscula. Nomes das nativas (`mostre`, `soma_de`...) não podem ser declarados.
- Uma local não repete outra local nem um parâmetro visível, mas pode esconder uma global. Blocos que não se enxergam podem repetir nomes. A variável do `conte` segue a mesma regra.
- Tipos com faixa, fichas e receitas só no nível do arquivo (a gramática garante).

### Tipos (`compativel`, `e_aritmetica`, `e_igualdade`, `e_relacional`)

| Regra | Exemplo de erro |
|---|---|
| A única conversão implícita é de inteiro para real | `um real não vira inteiro sozinho; use inteiro_de[...] ou arredonde[...]` |
| `/` dá sempre real; `quociente` e `resto` só aceitam inteiros | `'quociente' é só para inteiros; para reais use /` |
| Não existe concatenação de texto | `não existe concatenação de texto; use mostre["total: ", n]` |
| Comparação: número com número, texto com texto; lógicos só com `=` e `~=` | `valores lógicos não são ordenados; use = ou ~=` |
| `.e.`, `.ou.`, `.não.` só com lógicos; condições precisam ser lógicas | `a condição precisa ser lógica (um número não é verdadeiro nem falso)` |
| Fichas são atribuídas inteiras (mesma ficha); fileiras não | `fileiras não são atribuídas inteiras; copie posição por posição` |
| Fileiras e fichas não são comparadas nem mostradas inteiras | `'mostre' mostra valores básicos; fileiras e fichas não são mostradas inteiras` |
| Elementos de fileira: básico, com faixa ou ficha; campos de ficha: básico, com faixa ou fileira deles | `não há ficha dentro de ficha` |

### Expressões estáticas (conceito do Ada: `estatico`, `calcula`, `potencia`)

Uma expressão feita só de literais, constantes (`fixo em`) e operações aritméticas é **calculada na compilação** (`ctx.est`), com as mesmas regras da execução (32 bits, `quociente` truncando em direção a zero).

- São obrigatoriamente estáticos: limites de faixa e de fileira, `fixo em`, `pulando`, `com N casas` (0 a 10) e os valores dos `sendo`.
- Estouro, divisão por zero, expoente inteiro negativo e potência real inválida numa expressão estática são **erros de compilação**: `estouro de inteiro (calculado na compilação)`.
- Valor estático fora da faixa do tipo, índice estático fora da fileira e fatia estática fora da fileira também: `valor 13 fora da faixa 1 até 12 do tipo 'Mes'`, `índice 11 fora da faixa 1 até 10 da fileira 'v'`.
- `vale` e `fixo em` só com tipo básico ou com faixa. O literal `2147483648` só vale logo depois do `-`.

### Atribuição (`alvo`, `pode_alterar`)

- Não recebem atribuição: constante, variável do `conte`, parâmetro sem `muda` (nem posição ou campo dele), receita e fatia.
- Exemplo: `'n' é parâmetro só de leitura; declare-o com muda ou copie para uma local`.

### Controle (`condicional`, `durante`, `conte`, `conforme`, `interrupcao`)

- `conte`: início e fim inteiros; passo estático, diferente de zero. Com limites estáticos, um laço que nunca executa é erro: `este conte nunca executa (10 até 1 com passo 1); para contar para trás use pulando -1`.
- `conforme`: expressão inteira; cada `sendo` tem valores ou faixas estáticos; faixa vazia, valor repetido e (para expressão de tipo com faixa) valor fora da faixa são erros. Sem `contrario`, os ramos precisam cobrir a faixa inteira do tipo: `conforme não cobre todos os valores; acrescente contrario`.
- `basta` só dentro de `durante` ou `conte` (dentro de uma receita, só de laço da própria receita).

### Receitas e chamadas (`decl_receita`, `chamada`, `argumento_receita`, `nativa`, `retorno`)

- Número de argumentos igual ao de parâmetros; cada argumento compatível com o tipo do parâmetro (inteiro onde se espera real; tipo com faixa onde se espera o tipo-base e o contrário, com conferência).
- `muda`: o argumento é variável, posição, campo ou fatia (não constante, variável de `conte` nem parâmetro sem `muda`), e o tipo é **idêntico**.
- Fileira: o tipo do elemento é idêntico (`fileira de inteiro` não entra onde se espera `fileira de real`). Parâmetro `fileira de T` (sem faixa) aceita qualquer faixa e fatias; com faixa, só a mesma faixa.
- Fatia `v@(a até b)` só como argumento de nativa ou de parâmetro sem faixa, e nada vem depois dela.
- Receita com `dá` precisa de pelo menos um `devolva` com valor; procedimento usa `devolva` sozinho e não aparece em expressão. `devolva` fora de receita é erro.
- `garante` só em receita com `dá`; `devolvido` só dentro do `garante`. `exige` e `garante` são lógicos.
- Nativas: número e tipo dos argumentos conferidos (`soma_de` de fileira numérica, `tamanho` de fileira ou texto, `com N casas` só em `mostre`/`exiba` e só sobre número).

### Erros de execução (conferidos no programa gerado)

O que não dá para saber na compilação é conferido com o programa rodando. A mensagem sai na saída de erro com a linha, e o programa termina com código 1:

| Verificação | Mensagem |
|---|---|
| índice e fatia | `índice 11 fora da faixa 1 até 10 da fileira 'notas'`, `fatia 1 até 120 fora da faixa 1 até 100 da fileira 'dados'` |
| tipo com faixa | `valor 12.5 fora da faixa 0.0 até 10.0 do tipo 'Nota'` |
| aritmética | `divisão por zero`, `estouro de inteiro`, `raiz de número negativo`, `expoente inteiro negativo`, `potência real inválida` |
| contratos | `exigência de 'fatorial' não atendida` (linha da chamada), `garantia de 'g' não atendida` (linha do devolva) |
| receita | `receita 'media' terminou sem devolva` (linha da chamada) |
| reduções | `fileira vazia em 'media_de'` |
| entrada | `entrada acabou`, `entrada inválida: esperado um inteiro` |
| recursão sem fim | `Erro de execução: pilha esgotada (recursão sem fim ou profunda demais)` |
