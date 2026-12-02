# Quipo: regras léxicas, sintáticas e semânticas

Este documento atende ao item 3.2(a) do enunciado. As regras léxicas e sintáticas estão escritas para o ANTLR 4 em `gramatica/QuipoLexer.g4` e `gramatica/QuipoParser.g4`. A partir delas, o ANTLR gera o analisador léxico e o sintático (pasta `gerado/`). As regras semânticas estão em `fase3_semantica.py`.

O contrato é a **especificação entregue** (`projeto_final/especificacao/especificacao_quipo.html`, 28 páginas). As referências "seção 2" e "Item I" a "Item V" são as dela. As referências de seção do livro são a Aho, Lam, Sethi e Ullman, *Compiladores: princípios, técnicas e ferramentas*, 2ª ed. (Pearson, 2008).

Todas as mensagens deste documento foram conferidas rodando o compilador. As 7 mensagens de compilação e as 12 de execução que a especificação cita saem com o mesmo texto.

Antes da fase 1, `ler_fonte` (em `quipo.py`) decodifica o arquivo e a fase 1 normaliza o texto para Unicode NFC (especificação, seção 2, Codificação).

---

## 1. Regras léxicas (`QuipoLexer.g4`, `fase1_lexica.py`)

O analisador léxico escolhe sempre o **lexema mais longo**. Entre lexemas do mesmo tamanho, vence a regra escrita primeiro (a resolução de conflitos do Lex, livro, seção 3.5.3). Por isso as palavras reservadas vêm antes de `ID` (`conte` é palavra reservada, `contador` é nome) e `<=` vence `<`.

**Palavras reservadas não distinguem acento nem maiúscula.** Isso fica na própria gramática: cada letra é um fragmento que aceita as variantes (`fragment A_ : [aAáàâãäÁÀÂÃÄ]`, no fim de `QuipoLexer.g4`). Assim, `até`, `ATE` e `ate` são o mesmo token. A exceção é `é`: sem acento, ela se escreve `eh`, porque `e` é um nome livre. O Apêndice A da especificação sugere outro caminho (ler tudo como `ID` e consultar uma tabela depois de normalizar); os fragmentos dão o mesmo resultado sem código fora da gramática. Os nomes (`ID`) são comparados sem acento e sem maiúscula na análise semântica (`Média` = `media`; `tipos.normaliza`).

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

Os erros léxicos não dependem uns dos outros, então a fase 1 junta todos (`erros_lexicos`). A gramática tem tokens que existem só para reconhecer formas de outras linguagens e dar a sugestão certa (`ERRO_SIMBOLO`, `ERRO_CIENTIFICO`, `ERRO_TEXTO`, `OP_PONTO_INVALIDO`, `ERRO_CARACTERE`):

| Situação | Mensagem |
|---|---|
| `== != <> && \|\| ! { } ; := % ..` (tabela `SUGESTAO_SIMBOLO`) | `'&&' não existe na Quipo; use .e.`, `'==' não existe na Quipo; use = para comparar`, `';' não existe na Quipo; escreva uma sentença por linha`, `':=' não existe na Quipo; a atribuição é feita com recebe`, `'..' não existe na Quipo; faixas usam até (1 até 10)` |
| Número com expoente (`1e-6`) | `'1e-6' não existe; escreva o real por extenso (0.000001)` (um valor com mais de 30 algarismos aparece abreviado) |
| Texto com escape inválido | `escape inválido '\s' no texto (escapes aceitos: \n \t \" \\)` |
| Texto sem aspas de fechamento | `texto sem aspas de fechamento (o texto fica numa linha só, entre aspas)` |
| Lógico desconhecido (`.and.`, `.not.`) | `'.and.' não existe; os lógicos são .e. .ou. .não.` |
| `~`, `&` ou `\|` soltos (tabela `SUGESTAO_CARACTERE`) | `'~' não existe na Quipo; para negar use .não. (o diferente é ~=, com o = colado)`, `'&' não existe na Quipo; use .e.` |
| Real escrito pela metade (`.5`, `5.`) | `'.5' não é um real: escreva 0.5 (dígitos dos dois lados do ponto)` |
| Campo ou posição com ponto (`p.nome`, `v.1`, quando `p`/`v` foi declarado) | `o campo de ficha usa ':', não '.': escreva p:nome` |
| Caractere que não pertence à linguagem | `caractere inválido '§'` |
| Arquivo em UTF-8 com um byte inválido (`quipo.py`, `ler_fonte`) | `o arquivo não está em UTF-8 (byte 0xFF)` |

`ler_fonte` aceita UTF-8 com ou sem BOM, UTF-16 com BOM e arquivos todos em Latin-1, e troca os fins de linha CR LF e CR por LF.

---

## 2. Regras sintáticas (`QuipoParser.g4`, `fase2_sintatica.py`)

A gramática é a do Apêndice A da especificação (`NL` = quebra de linha):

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

O ANTLR 4 gera um analisador **descendente**, por descida recursiva: cada regra vira um método do `QuipoParser` (livro, seção 4.4.1), e o ALL(*) escolhe a alternativa olhando quantos tokens precisar à frente. Como todo bloco é fechado por `>>`, não há o "else pendente" (seção 4.3.2): cada `contrário` pertence ao `quando` cujo bloco acabou de fechar.

**A precedência está na cadeia de regras das expressões.** Cada nível da tabela do Item II é uma regra, e cada regra chama a do nível seguinte, como no esquema expressão/termo/fator do livro (seções 2.2.6 e 4.1.2). A gramática não tem recursão à esquerda (seção 4.3.3): a repetição `( op x )*` faz o papel dela.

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

A análise para no **primeiro** erro sintático (livro, seções 4.1.3 e 4.1.4: das estratégias de recuperação, escolhemos parar e dar uma mensagem específica para os erros comuns). Depois de um erro a árvore fica incompleta, e os erros seguintes seriam ruído. O ouvinte padrão do ANTLR, que escreveria na saída de erro, é trocado pelo `Coletor` (`fase2_sintatica.analisa`). `explica` olha o token que falhou e os vizinhos e troca a mensagem do ANTLR por uma dica. Os casos são testados em ordem; os de declaração estão em `dica_de_tipo` e os de escrita (índice, número, bloco) em `dica_de_escrita`; o bloco sem `>>` está em `fim_do_programa`:

| Situação | Mensagem |
|---|---|
| `x = 5` | `'=' só compara; a atribuição é feita com recebe (x recebe 5)` |
| `if`, `while`, `print x`, `return` ... (tabela `SUGESTAO_PALAVRA`) | `'if' não existe; use quando c << ... >>`, `'while' não existe; use durante c << ... >>`, `'print' não existe; use mostre[...]`, `'return' não existe; use devolva` |
| `a > 0 e b > 0` | `'e' não é operador; para a conjunção use .e.` |
| `mostre(x)`, `f(x)` | `'(' inesperado: chamadas usam colchetes, como mostre[x]` |
| `v[1] recebe 2` | `não se atribui a uma chamada; posição de fileira usa @: v@1 recebe ...` |
| `a < b < c` | `'<' inesperado: comparações não se encadeiam; use a < b .e. b < c` |
| bloco sem `>>` | `o programa terminou antes do esperado: o bloco aberto com '<<' na linha 3 não foi fechado com '>>'` |
| `contrario` solto | `'contrario' precisa vir logo depois do bloco de um 'quando': quando CONDIÇÃO << ... >> contrario << ... >>` |
| `conte i de 1 até 10` | `o 'conte' se escreve: conte i em INÍCIO até FIM << ... >>` |
| `receita f(x é inteiro)` | `os parâmetros vêm depois de 'usa', sem parênteses: receita f usa NOME é TIPO, NOME é TIPO dá TIPO << ... >>` |
| `receita f dá real usa ...` | `a ordem do cabeçalho é: receita f usa PARÂMETROS dá TIPO exige CONDIÇÃO garante CONDIÇÃO << ... >> (cada parte é opcional, mas vem nessa ordem)` |
| `receita` dentro de bloco | `'receita' só pode ser declarada no nível do arquivo, fora de qualquer << >> (o bloco aberto com '<<' na linha 2 ainda não foi fechado)` |
| `resto é inteiro` | `'resto' é palavra reservada e não pode ser usada como nome` (só quando o erro é mesmo nessa palavra) |
| `a => b`, `a =< b`, `a /= b` (tabela `PARES`) | `'=>' não existe na Quipo; use >=`, `'/=' não existe na Quipo; use ~= para diferente` |
| `x += 1`, `x++` | `'+=' não existe na Quipo; escreva x recebe x + ...`, `'++' não existe na Quipo; escreva x recebe x + 1` |
| `x é inteiro 3`, `x é inteiro -3` | `para dar valor inicial use vale: escreva x é inteiro vale 3` |
| `x é inteiro = 5` | `o valor inicial usa vale, não '=': escreva x é inteiro vale 5` |
| `x vale 3` | `'vale' só aparece na declaração (x é TIPO vale ...); para mudar o valor use x recebe ...` |
| `xé inteiro`, `x inteiro` | `falta espaço antes do 'é': escreva x é inteiro ...`, `falta o 'é': escreva x é inteiro ...` |
| `tipo Nota é real de 0 até 10` (forma antiga) | `o tipo com faixa não leva 'de': escreva tipo Nota é real 0 até 10 (o 'de' só aparece em fileira)` |
| outro erro numa linha `tipo` | `o tipo com faixa se escreve: tipo NOME é inteiro A até B (ou real A até B)` |
| `x é vale 3` | `falta o tipo depois do 'é': escreva x é TIPO vale ...` |
| `receita dá inteiro` | `falta o nome da receita: receita NOME usa PARÂMETROS dá TIPO << ... >>` |
| `v é fileira de real` fora de parâmetro | `fileira sem faixa (fileira de TIPO) só existe em parâmetro de receita; aqui escreva fileira INÍCIO até FIM de TIPO` |
| `fileira 1 até 10 real` | `falta o 'de' antes do tipo do elemento: fileira INÍCIO até FIM de real` |
| `fileira 10 de real` | `a fileira se escreve: fileira INÍCIO até FIM de TIPO (por exemplo, fileira 1 até 10 de real)` |
| fileira de fileira | `não há fileira de fileira: o elemento é tipo básico, tipo com faixa ou ficha` |
| `receita f dá fileira ...` | `uma receita devolve tipo básico ou com faixa (não se devolve fileira nem ficha)` |
| `x recebe 3,14` | `o real usa ponto, não vírgula: escreva 3.14` |
| `v@i+1 recebe 2` | `índice calculado vai entre parênteses: escreva v@(i + 1) recebe ...` |
| `a = .não. b` | `depois de uma comparação, a negação precisa de parênteses: a = (.não. b)` |
| `quando x é 5` | `'é' declara, não compara; para comparar use =: x = ...` |
| `quando x > 0 mostre[x]` | `falta '<<' depois do cabeçalho: quando CONDIÇÃO << ... >>` |
| `quando x > 0 entao <<` | `'entao' não existe na Quipo: depois do cabeçalho vem direto o '<<' (quando CONDIÇÃO << ... >>)` |
| cabeçalho sem `<<` (nem na linha seguinte) | `falta o '<<' que abre o bloco (quando CONDIÇÃO << ... >>); o cabeçalho está na linha 2, e o '<<' pode ficar nela ou na linha seguinte` |
| cabeçalho quebrado em duas linhas | `o cabeçalho fica numa linha só (não há continuação de linha): junte o 'dá' à linha 1` |
| `quando x > 0:` | `o ':' não abre bloco na Quipo; use << e >>: quando CONDIÇÃO << ... >>` |

Aninhamento extremo no próprio programa (dezenas de milhares de parênteses ou blocos um dentro do outro) não derruba o compilador. A compilação roda numa thread com 512 MB de pilha (`quipo.py`, `compila_com_pilha_grande`). Se mesmo assim a recursão estourar, sai `Erro sintático na linha N: o programa tem aninhamento profundo demais (expressões ou blocos aninhados demais)`, com a linha do trecho mais interno (`linha_do_aninhamento`).

---

## 3. Regras semânticas (`fase3_semantica.py`)

A análise semântica percorre a árvore uma vez, de cima para baixo, na ordem do texto (a especificação exige declarar antes de usar, então uma passada basta). Ela **anota** cada nó para a geração de código: `ctx.t` (tipo), `ctx.est` (valor estático, se houver), `ctx.sim` (símbolo). Em termos do livro (capítulo 5), o tipo e o valor estático são atributos **sintetizados** (vêm dos filhos); o escopo atual e a receita em análise fazem o papel de atributos **herdados**.

A tabela de símbolos é uma pilha de dicionários (`Analisador.escopos`; `escopos[0]` é o global), uma tabela por escopo encadeada à de fora (livro, seção 2.7): `declara` insere, `procura` busca do escopo atual até o global. Os tipos são expressões de tipo (seção 6.3.1) em `tipos.py`: `Basico`, `Faixa`, `Fileira`, `Ficha`. Ficha é equivalente só por nome (a mesma declaração); fileira, pela estrutura (mesmo elemento e, se houver, mesma faixa) (seção 6.3.2; `tipos.mesmo_tipo`).

A análise não para no primeiro erro: junta todos e os mostra em ordem de linha. Uma expressão que já deu erro recebe o tipo especial `ERRO` (`tipos.ERRO`), que não gera novos erros (evita erros em cascata).

**Rastreabilidade.** As regras estão numeradas de S1 a S31. Ao lado de cada uma vêm a seção da especificação de onde ela sai e o método de `fase3_semantica.py` que a verifica. No código, a regra aparece na docstring desse método (`Regra S22`, `Regras S14 e S16`) ou num comentário na linha exata (`# S15`). Para achar uma regra: `grep -nw S12 fase3_semantica.py`; para listar todas: `grep -nE "S[0-9]+" fase3_semantica.py`.

### Declarações e escopo (`declara`, `procura`, `bloco`)

- **S1.** Tudo é declarado antes de ser usado: tipos, fichas, constantes, variáveis e receitas. Uma receita pode chamar a si mesma. *(spec: seção 2, Ordem; Item V, Ordem e recursão. Código: `procura`, `nao_declarado`, `tipo_base`, `chamada`, `e_primaria`, `decl_receita`.)*
- **S2.** Três espaços de nomes: (1) variáveis, constantes e receitas; (2) tipos com faixa e fichas; (3) os campos de cada ficha. *(spec: seção 2, Nomes. Código: `declara`, `registra_tipo`, `decl_ficha`.)*
- **S3.** Nomes são comparados sem acento e sem maiúscula. Nomes das nativas (`mostre`, `soma_de`...) não podem ser declarados. *(spec: seção 2, Nomes; Palavras reservadas. Código: `declara`, `procura`.)*
- **S4.** Uma local não repete outra local nem um parâmetro visível, mas pode esconder uma global. Blocos que não se enxergam podem repetir nomes. A variável do `conte` segue a mesma regra. *(spec: Item V, Variável local. Código: `declara`, `bloco`.)*
- **S5.** Tipos com faixa, fichas e receitas só no nível do arquivo (a gramática garante). *(spec: Item I, Regras; Item V, Ordem e recursão. Código: gramática; `programa`.)*

### Tipos (`compativel`, `e_aritmetica`, `e_igualdade`, `e_relacional`; livro, seção 6.5)

| | Regra | Exemplo de erro | spec | Código |
|---|---|---|---|---|
| **S6** | A única conversão implícita é de inteiro para real (coerção de alargamento, seção 6.5.2) | `um real não vira inteiro sozinho; use inteiro_de[...] ou arredonde[...]` | Item I, Regras | `compativel` |
| **S7** | `/` dá sempre real; `quociente` e `resto` só aceitam inteiros | `'quociente' é só para inteiros; para reais use /` | Item II | `e_aritmetica` |
| **S8** | Não existe concatenação de texto | `não existe concatenação de texto; use mostre["total: ", n]` | Item II | `e_aritmetica` |
| **S9** | Comparação: número com número, texto com texto; lógicos só com `=` e `~=` | `valores lógicos não são ordenados; use = ou ~=`, `não se ordena texto com inteiro` | Item II | `e_igualdade`, `e_relacional` |
| **S10** | `.e.`, `.ou.`, `.não.` só com lógicos; condições precisam ser lógicas | `a condição precisa ser lógica (um número não é verdadeiro nem falso)`, `.e. liga valores lógicos, não real` | Item II | `e_logica`, `e_nao`, `condicao` |
| **S11** | Fichas são atribuídas inteiras (mesma ficha); fileiras não | `fileiras não são atribuídas inteiras; copie posição por posição` | Item I, Regras | `compativel` |
| **S12** | Fileiras e fichas não são comparadas nem mostradas inteiras | `'mostre' mostra valores básicos; fileiras e fichas não são mostradas inteiras` | Item I, Regras | `e_igualdade`, `nativa` |
| **S13** | Elementos de fileira: básico, com faixa ou ficha; campos de ficha: básico, com faixa ou fileira deles | `não há ficha dentro de ficha (o campo 'prox' é da própria ficha 'No')` | Item I, Regras | gramática; `decl_ficha`, `contem_a_si_mesma` |

### Expressões estáticas (conceito do Ada: `estatico`, `calcula`, `potencia`)

- **S14.** Uma expressão feita só de literais, constantes (`fixo em`) e operações aritméticas é **calculada na compilação** (`ctx.est`), com as mesmas regras da execução (32 bits, `quociente` truncando em direção a zero). *(spec: seção 2, Expressão estática. Código: `e_aritmetica`, `calcula`, `e_unaria`, `e_potencia`, `quociente`, `resto`, `potencia`.)*
- **S15.** São obrigatoriamente estáticos: limites de faixa e de fileira, `fixo em`, `pulando`, `com N casas` (0 a 10) e os valores dos `sendo`. *(spec: seção 2, Expressão estática. Código: `estatico`, chamado de `decl_tipo`, `tipo`, `declaracao`, `conte`, `nativa` e `conforme`.)*
- **S16.** Estouro, divisão por zero, expoente inteiro negativo e potência real inválida numa expressão estática são **erros de compilação**: `estouro de inteiro (calculado na compilação)`, `divisão por zero (calculado na compilação)`. *(spec: Item II, Verificações. Código: `confere_int`, `quociente`, `resto`, `potencia`, `calcula`, `e_aritmetica`, `e_unaria`, `e_potencia`.)*
- **S17.** Valor estático fora da faixa do tipo, índice estático fora da fileira e fatia estática fora da fileira também: `valor 13 fora da faixa 1 até 12 do tipo 'Mes'`, `índice 11 fora da faixa 1 até 10 da fileira 'v'`. *(spec: Item I, Tipo com faixa e Regras; Item I, Fileira (fatia). Código: `compativel`, `seletores`.)*
- **S18.** `vale` e `fixo em` só com tipo básico ou com faixa. O literal `2147483648` só vale logo depois do `-`. *(spec: Item I, Regras; seção 2, Literal inteiro. Código: `declaracao`, `e_primaria`, `logo_apos_menos`.)*
- **S19.** Literais que não cabem (`e_primaria`): `o literal 3000000000 não cabe em 32 bits`, `o literal 10000000000000000000... não cabe em real` (passa de cerca de 1.8 × 10^308). Números muito longos aparecem abreviados. É erro semântico, e não léxico, porque depende do contexto: `2147483648` é aceito depois do `-`. *(spec: seção 2, Literal inteiro e Literal real. Código: `e_primaria`.)*
- **S20.** Tamanho (`tipo`, `decl_ficha`): uma fileira ou ficha guarda no máximo 100.000.000 valores (`MAIOR_FILEIRA`): `fileira grande demais (2000000000 posições; o máximo é 100000000)`. *(limite de implementação, não está na spec: acima disso o ligador falha ou falta memória. Código: `tipo`, `decl_ficha`.)*

### Atribuição (`alvo`, `pode_alterar`)

- **S21.** Não recebem atribuição: constante, variável do `conte`, parâmetro sem `muda` (nem posição ou campo dele), receita e fatia. Exemplo: `'n' é parâmetro só de leitura; declare-o com muda ou copie para uma local`. *(spec: Item IV, Atribuição; Item V, Modos de parâmetro e Constante; Item IV, Repetição. Código: `alvo`, `pode_alterar`, `seletores`.)*

### Controle (`condicional`, `durante`, `conte`, `conforme`, `interrupcao`)

- **S22.** `conte`: início e fim inteiros; passo estático, diferente de zero. Com limites estáticos, um laço que nunca executa é erro: `este conte nunca executa (10 até 1 com passo 1); para contar para trás use pulando -1`. *(spec: Item IV, Repetição. Código: `conte`.)*
- **S23.** `conforme`: expressão inteira; cada `sendo` tem valores ou faixas estáticos; faixa vazia, valor repetido e (para expressão de tipo com faixa) valor fora da faixa são erros. Sem `contrario`, os ramos precisam cobrir a faixa inteira do tipo: `conforme não cobre todos os valores; acrescente contrario`. *(spec: Item IV, Seleção completa. Código: `conforme`.)*
- **S24.** `basta` só dentro de `durante` ou `conte` (dentro de uma receita, só de laço da própria receita). *(spec: Item IV, Repetição. Código: `interrupcao`.)*

### Receitas e chamadas (`decl_receita`, `chamada`, `argumento_receita`, `nativa`, `retorno`)

- **S25.** Número de argumentos igual ao de parâmetros; cada argumento compatível com o tipo do parâmetro (inteiro onde se espera real; tipo com faixa onde se espera o tipo-base e o contrário, com conferência). *(spec: Item V, Chamada. Código: `chamada`, `argumento_receita`.)*
- **S26.** `muda`: o argumento é variável, posição, campo ou fatia (não constante, variável de `conte` nem parâmetro sem `muda`), e o tipo é **idêntico**. *(spec: Item V, Modos de parâmetro e Chamada. Código: `argumento_receita`, `pode_alterar`.)*
- **S27.** Fileira: o tipo do elemento é idêntico (`fileira de inteiro` não entra onde se espera `fileira de real`). Parâmetro `fileira de T` (sem faixa) aceita qualquer faixa e fatias; com faixa, só a mesma faixa. *(spec: Item V, Fileira de qualquer faixa e Chamada. Código: `argumento_receita`.)*
- **S28.** Fatia `v@(a até b)` só como argumento de nativa ou de parâmetro sem faixa, e nada vem depois dela. *(spec: Item I, Fileira (fatia). Código: `seletores`, `argumento_solto`.)*
- **S29.** Receita com `dá` precisa de pelo menos um `devolva` com valor; procedimento usa `devolva` sozinho e não aparece em expressão. `devolva` fora de receita é erro. *(spec: Item V, Retorno e Chamada. Código: `decl_receita`, `retorno`, `chamada`.)*
- **S30.** `garante` só em receita com `dá`; `devolvido` só dentro do `garante`. `exige` e `garante` são lógicos. *(spec: Item V, Exigência e Garantia. Código: `decl_receita`, `e_primaria`, `condicao`.)*
- **S31.** Nativas: número e tipo dos argumentos conferidos (`soma_de` de fileira numérica, `tamanho` de fileira ou texto, `com N casas` só em `mostre`/`exiba` e só sobre número). *(spec: Item III. Código: `nativa`, `argumento_solto`.)*

### Mensagens dos erros semânticos

Quando dá, a mensagem diz o nome envolvido e a forma certa. As citadas na especificação aparecem com o mesmo texto: `'n' é parâmetro só de leitura; declare-o com muda ou copie para uma local`, `'calcula' é chamada antes de ser declarada` e `conforme não cobre todos os valores; acrescente contrario`.

| Situação | Mensagem |
|---|---|
| Nome usado antes da linha em que é declarado (S1) | `'x' é usado antes de ser declarado (linha 2)`; dentro de uma receita, acrescenta `uma receita só enxerga as globais declaradas antes dela` |
| Receita chamada antes da declaração (S1) | `'calcula' é chamada antes de ser declarada` |
| Tipo usado antes da declaração (S1) | `o tipo 'Nota' só é declarado na linha 2 (tipos e fichas são declarados antes do uso)` |
| Nome de outra linguagem não declarado (S1) | `'true' não foi declarado; na Quipo use verdade`, `o tipo 'int' não foi declarado; na Quipo use inteiro`, `'print' não foi declarada; na Quipo use mostre[...]`, `'comprimento' não foi declarada; na Quipo use tamanho[...]` (tabelas `DICA_VALOR`, `DICA_TIPO` e `DICA_CHAMADA`; se o programa declarou o nome, não há dica) |
| Nome repetido com outra grafia (S3) | `'X' já foi declarado na linha 1 (maiúsculas e acentos não contam: 'X' e 'x' são o mesmo nome)` |
| Ficha que contém a si mesma (S13) | `não há ficha dentro de ficha (o campo 'prox' é da própria ficha 'No')` |
| Valor de tipo errado (S6, S25, S29) | `'nome' é texto, mas o valor é inteiro`, `a constante 'PI' é real, mas o valor é texto`, `'v@2' é lógico, mas o valor é inteiro`, `o parâmetro 'n' de 'repete' é inteiro, mas o argumento é texto`, `o tipo devolvido por 'f' é inteiro, mas o valor do devolva é texto` |

Uma constante cujo `fixo em` dá erro (tipo errado, valor fora da faixa ou expressão que não é estática) fica com o tipo `ERRO`: o erro aparece uma vez, na declaração, e os usos dela (num limite de fileira, numa conta) não geram erros em cascata.

---

## 4. Erros de execução (conferidos no programa gerado)

O que não dá para saber na compilação é conferido com o programa rodando, como o `Constraint_Error` do Ada. A mensagem sai na **saída de erro** (especificação, Item V, Erros de execução), com a linha, e o programa termina com código 1. Antes de escrever, a saída padrão é esvaziada, então o que o programa já imprimiu continua aparecendo.

A conferência tem duas partes. **Na IR** fica a decisão de conferir: a chamada da função de conferência, o teste do bit de estouro ou do divisor, o desvio para o bloco de erro. **Em `ambiente_execucao.c`** fica o corpo das funções que comparam e escrevem a mensagem. Por isso, à pergunta "onde o índice é conferido?", a resposta é: a fase 4 emite `call @qp_indice(i, primeiro, último, "v", linha)` (`fase4_gerador_llvm.py`, `aplica`), e a comparação `i < lo || i > hi` está em `ambiente_execucao.c`, `qp_indice`. Um índice estático numa fileira com faixa já foi conferido na compilação (S17) e não gera chamada.

| Verificação | Mensagem | Onde é decidida (IR, fase 4) | Onde é conferida e escrita (`ambiente_execucao.c`) |
|---|---|---|---|
| índice | `índice 11 fora da faixa 1 até 10 da fileira 'notas'` | `aplica` | `qp_indice` |
| fatia | `fatia 1 até 120 fora da faixa 1 até 100 da fileira 'dados'` | `aplica` | `qp_confere_fatia` |
| tipo com faixa | `valor 12.5 fora da faixa 0.0 até 10.0 do tipo 'Nota'` | `converte` | `qp_confere_inteiro`, `qp_confere_real` |
| `+ - *` e `-x` inteiros | `estouro de inteiro` | `binaria`, `negativo_inteiro`: `llvm.sadd/ssub/smul.with.overflow` e desvio | `qp_erro_estouro` (só a mensagem) |
| `/` | `divisão por zero` | `binaria`: `fcmp oeq b, 0.0` e desvio | `qp_erro_divisao` (só a mensagem) |
| `quociente`, `resto` | `divisão por zero`, `estouro de inteiro` | `binaria` | `qp_quociente`, `qp_resto` (também o divisor −1) |
| `^` | `expoente inteiro negativo`, `estouro de inteiro`, `potência real inválida` | `v_potencia` | `qp_potencia_inteiro`, `qp_potencia_real` |
| `raiz`, `inteiro_de`, `arredonde`, `absoluto` | `raiz de número negativo`, `estouro de inteiro` | `nativa` | `qp_raiz`, `qp_inteiro_de`, `qp_arredonde`, `qp_absoluto` |
| `exige` | `exigência de 'fatorial' não atendida` (linha da chamada) | `receita`: condição e desvio | `qp_erro_exige` (só a mensagem) |
| `garante` | `garantia de 'g' não atendida` (linha do devolva) | `retorno`: condição e desvio | `qp_erro_garante` (só a mensagem) |
| receita sem `devolva` | `receita 'media' terminou sem devolva` (linha da chamada) | `receita` | `qp_erro_sem_devolva` |
| reduções | `fileira vazia em 'media_de'` | `nativa` | `qp_media_*`, `qp_maior_*`, `qp_menor_*` (função `vazia`) |
| entrada | `entrada acabou`, `entrada inválida: esperado um inteiro` | `nativa` | `qp_pegue_inteiro`, `qp_pegue_real`, `qp_pegue_texto` |
| recursão sem fim | `Erro de execução: pilha esgotada (recursão sem fim ou profunda demais)` (sem linha) | `receita`: `call @qp_confere_pilha()` no início de cada receita | `qp_confere_pilha`; reserva: tratador de `SIGSEGV`/`SIGBUS` (`pilha_esgotada`) |
