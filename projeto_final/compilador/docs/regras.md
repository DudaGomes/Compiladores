# Quipo: regras léxicas, sintáticas e semânticas

Este documento atende ao item 3.2(a) do enunciado. As regras léxicas e sintáticas estão
escritas para o ANTLR 4 em `gramatica/QuipoLexer.g4` e `gramatica/QuipoParser.g4`; o ANTLR gera a
partir delas o analisador léxico e o sintático (pasta `gerado/`). As regras semânticas estão
implementadas em `fase3_semantica.py`; no código, cada regra aparece como `Regra Sxx`
(ex.: procure `Regra S20` para achar a verificação do `conte`).

O código-fonte é normalizado antes da análise: UTF-8 (com ou sem BOM), quebras de linha `\r\n`
convertidas para `\n` e normalização Unicode NFC.

---

## 1. Regras léxicas (`QuipoLexer.g4`)

O analisador léxico escolhe sempre o **lexema mais longo**; entre lexemas de mesmo tamanho, vence a
regra escrita primeiro. Por isso as palavras reservadas vêm antes de `ID` (`conte` é palavra
reservada, `contador` é identificador) e `<=` vence `<`.

| Token | Padrão | Exemplos |
|---|---|---|
| Palavras reservadas | `inteiro real texto logico/lógico fileira ficha tipo até/ate é/eh vale fixo em de recebe quando contrario/contrário durante conte pulando basta receita usa dá/da exige devolva com casas/casa verdade mentira quociente resto` | `quando`, `até` |
| `ID` | `[letra _] [letra dígito _]*` (letras com acento são aceitas) | `média`, `total_1` |
| `INT_LIT` | `[0-9]+` | `42` |
| `REAL_LIT` | `[0-9]+ . [0-9]+` | `3.14` |
| `TEXTO_LIT` | `"` ... `"` numa linha, escapes `\n \t \" \\` | `"Olá\n"` |
| Operadores | `+ - * / ^ = ~= < <= > >= .e. .ou. .nao./.não.` | |
| Delimitadores | `<< >> [ ] ( ) , @ :` | |
| `NL` | quebra de linha (separa sentenças) | |
| Ignorados | espaços, tabulações, comentários `#` até o fim da linha | |

### Erros léxicos (todos são informados, com a linha)

| Situação | Mensagem |
|---|---|
| Símbolo que não pertence à linguagem | `Erro léxico na linha N: símbolo inválido '$'` |
| Símbolo de outra linguagem (`== != && \|\| ! ~ /\ \/ { } ; := % ..`) | `Erro léxico na linha N: '==' não existe na Quipo: use '=' para comparar` |
| Texto sem aspas de fechamento ou escape inválido | `Erro léxico na linha N: texto sem aspas de fechamento ou com escape inválido ...` |
| Inteiro maior que 2147483647 | `Erro léxico na linha N: o número ... não cabe em inteiro` |

---

## 2. Regras sintáticas (`QuipoParser.g4`)

Gramática em EBNF (`NL` = quebra de linha). Uma sentença por linha; blocos entre `<<` e `>>`.
A precedência dos operadores está codificada na escada de regras `expr → ou → e → nao → igualdade →
relacional → aditiva → mult → unaria → potencia → posfixa → primaria` (da mais fraca para a mais
forte), como no esquema expressão/termo/fator do livro.

```
programa    → NL* ( item ( NL+ item )* )? NL* EOF
item        → declTipo | declFicha | declReceita | sentenca
declTipo    → 'tipo' ID 'é' ( 'inteiro' | 'real' ) 'de' limiteNum 'até' limiteNum
limiteNum   → '-'? ( INT | REAL ) | ID
declFicha   → 'ficha' ID '<<' NL* campo ( NL+ campo )* NL* '>>'
campo       → ID 'é' tipo
declReceita → 'receita' ID ( 'usa' param ( ',' param )* )? ( 'dá' tipoRetorno )? ( 'exige' expr )? bloco
param       → ID 'é' tipo
tipoRetorno → tipoBasico | ID                                     (ID = tipo com faixa)
bloco       → '<<' NL* ( sentenca ( NL+ sentenca )* )? NL* '>>'
sentenca    → declaracao | atribuicao | chamada | condicional | durante | conte | interrupcao | retorno
declaracao  → ID 'é' tipo ( 'vale' expr | 'fixo' 'em' literal )?
literal     → '-'? ( INT | REAL ) | TEXTO | 'verdade' | 'mentira'
tipo        → tipoBasico | 'fileira' limite 'até' limite 'de' ( tipoBasico | ID ) | ID
limite      → '-'? INT | ID
tipoBasico  → 'inteiro' | 'real' | 'texto' | 'lógico'
atribuicao  → ID seletor* 'recebe' expr
seletor     → '@' ( '-'? INT | ID | '(' expr ')' ) | ':' ID
condicional → 'quando' expr bloco ( NL* 'contrario' ( condicional | bloco ) )?
durante     → 'durante' expr bloco
conte       → 'conte' ID 'em' expr 'até' expr ( 'pulando' '-'? INT )? bloco
interrupcao → 'basta'
retorno     → 'devolva' expr?
chamada     → ID '[' ( argumento ( ',' argumento )* )? ']'
argumento   → expr ( 'com' INT ( 'casas' | 'casa' ) )?
expr        → ou
ou          → e ( '.ou.' e )*
e           → nao ( '.e.' nao )*
nao         → '.nao.' nao | igualdade
igualdade   → relacional ( ( '=' | '~=' ) relacional )?          (não associativo)
relacional  → aditiva ( ( '<' | '<=' | '>' | '>=' ) aditiva )?   (não associativo)
aditiva     → mult ( ( '+' | '-' ) mult )*
mult        → unaria ( ( '*' | '/' | 'quociente' | 'resto' ) unaria )*
unaria      → '-' unaria | potencia
potencia    → posfixa ( '^' unaria )?                             (associa à direita)
posfixa     → primaria seletor*
primaria    → INT | REAL | TEXTO | 'verdade' | 'mentira' | chamada | ID | '(' expr ')'
```

### Erros sintáticos

A análise para no **primeiro** erro sintático, informando a linha. Para os erros típicos, a
mensagem traz a correção:

| Programa | Mensagem |
|---|---|
| `x = 5` | `Erro sintático na linha N: para atribuir use 'recebe' (o '=' só compara)` |
| `mostre(1)` | `Erro sintático na linha N: chamadas usam colchetes: escreva mostre[...]` |
| `v[1] recebe 2` | `Erro sintático na linha N: posição de fileira usa '@': escreva v@índice recebe ...` |
| `quando a > 0 e b > 0 ...` | `Erro sintático na linha N: o operador lógico se escreve '.e.'` |
| `receita é real` | `Erro sintático na linha N: 'receita' é palavra reservada e não pode ser usada como nome` |
| `contrario << ... >>` sem `quando` antes | `Erro sintático na linha N: 'contrario' precisa vir logo depois do bloco de um 'quando': quando CONDIÇÃO << ... >> contrario << ... >>` |
| `quando x > 0 contrario << ... >>` | `Erro sintático na linha N: falta o bloco << ... >> do 'quando' antes do 'contrario'` |
| `conte i em 1 a 10`, `conte i de 1 até 10`, `conte i = 1 até 10` | `Erro sintático na linha N: o 'conte' se escreve: conte i em INÍCIO até FIM << ... >>` |
| `receita f(x é inteiro) dá inteiro` | `Erro sintático na linha N: os parâmetros vêm depois de 'usa', sem parênteses: receita f usa a é inteiro, b é inteiro dá TIPO << ... >>` |
| `receita f() dá inteiro` | `Erro sintático na linha N: receita sem parâmetros não leva parênteses: escreva receita f << ... >> ou receita f dá TIPO << ... >>` |
| `receita f dá real usa n é inteiro` | `Erro sintático na linha N: a ordem do cabeçalho é: receita f usa PARÂMETROS dá TIPO exige CONDIÇÃO << ... >> (cada parte é opcional, mas vem nessa ordem)` |
| `receita f usa a é inteiro usa b é real` | `Erro sintático na linha N: os parâmetros vêm num só 'usa', separados por vírgula: usa a é inteiro, b é inteiro` |
| bloco sem `>>` | `Erro sintático na linha N: fim do programa inesperado: falta ... fechar um bloco com '>>'` |

---

## 3. Regras semânticas (`fase3_semantica.py`)

A análise semântica percorre a árvore sintática em **duas passadas**:

1. em ordem: tipos com faixa, fichas, constantes globais e a **assinatura** de todas as receitas
   (por isso uma receita pode ser chamada antes de ser declarada);
2. em ordem: variáveis globais, sentenças do programa principal e corpos das receitas.

As tabelas de símbolos são encadeadas (livro, seção 2.7): a global e, acima dela, uma por receita,
por bloco `<< >>` e por laço `conte`. Toda subexpressão com erro recebe o tipo interno `erro`, que
se propaga sem gerar novas mensagens. **Todos** os erros semânticos são informados, em ordem de linha.

### Declarações e escopo
- S1. Um nome só pode ser usado depois de declarado. Uma variável ou constante **global** só é
  visível a partir da sua linha (inclusive dentro das receitas escritas depois dela).
- S2. Nomes de nativas e palavras reservadas não podem ser declarados.
- S3. No nível do arquivo, variáveis, constantes, receitas, fichas e tipos compartilham um único
  espaço de nomes: repetir um nome é erro.
- S4. Num bloco, um nome não pode repetir o de outra local ou parâmetro visível; ele só pode esconder
  uma variável ou constante global. A variável do `conte` segue a mesma regra.
- S5. `fixo em` só com tipo básico, e o literal precisa ser do tipo declarado (inteiro aceito em real).
  Atribuir a uma constante ou à variável do `conte` é erro.
- S6. `vale` só com tipo básico ou tipo com faixa.

### Tipos
- S7. Fileira `A até B`: A e B inteiros (literais ou constantes inteiras), com A ≤ B; elemento de
  tipo básico, tipo com faixa ou ficha.
- S8. Ficha: campos com nomes distintos, de tipo básico, tipo com faixa ou fileira desses tipos.
- S9. Tipo com faixa: tipo-base inteiro ou real; limites literais ou constantes; num tipo inteiro,
  limite real é erro; A ≤ B.
- S10. A única conversão implícita é de inteiro para real.

### Atribuição e armazenamento
- S11. `alvo recebe expr`: o alvo é variável, posição `v@i` ou campo `p:c`, de tipo básico ou com
  faixa (fileira e ficha não são atribuídas inteiras); o tipo da expressão precisa ser compatível.
- S12. Valor guardado num tipo com faixa: se for **expressão constante** (literais, constantes e
  operadores), é verificado na compilação; senão, durante a execução.
- S13. Índice de fileira: inteiro; índice constante fora da faixa é erro de compilação.
- S14. `@` só em fileira; `:` só em ficha com o campo existente; seletores só sobre variáveis.

### Expressões (item II da especificação)
- S15. `+ - *`: números (inteiro se ambos inteiros); `/`: números, resultado real;
  `quociente`, `resto`: inteiros; `^`: números; `-` unário: número.
- S16. `< <= > >=`: número com número ou texto com texto; `= ~=`: mesmo tipo básico (inteiro com
  real aceito); nunca fileira ou ficha; lógicos não são ordenados.
- S17. `.e. .ou. .nao.`: lógicos.
- S18. Divisão por zero e potência inteira com expoente negativo são verificadas **durante a
  execução**, mesmo quando o divisor ou o expoente é constante (item II da especificação): um ramo
  que nunca executa não impede a compilação.

### Controle
- S19. A condição de `quando` e `durante` é lógica.
- S20. Os limites do `conte` são inteiros; o passo `pulando` é diferente de zero.
- S21. `basta` só dentro de `durante` ou `conte`.

### Receitas e chamadas
- S22. Parâmetros com nomes distintos; retorno só de tipo básico ou tipo com faixa.
- S23. `exige`: expressão lógica sobre parâmetros e globais.
- S24. Receita com `dá` precisa de pelo menos um `devolva` com valor compatível; `devolva` sem valor
  só em procedimento; `devolva` fora de receita é erro.
- S25. Chamada: a receita precisa existir; número de argumentos igual ao de parâmetros; cada
  argumento compatível com o parâmetro; fileira com a mesma faixa e o mesmo elemento; ficha da
  mesma ficha; argumento por referência (fileira/ficha) precisa ser variável, posição ou campo.
- S26. Procedimento (sem `dá`) e as nativas `mostre`/`exiba` não podem ser usados em expressão.
- S27. Nativas: número e tipos dos argumentos verificados (tabela do item III);
  `com N casas` só em argumentos numéricos de `mostre`/`exiba`, com N de 0 a 10.

### Erros de execução (verificados no programa gerado)
Índice fora da faixa, valor fora da faixa de um tipo, exigência não atendida (com a linha da
chamada), divisão por zero, raiz de número negativo, potência inteira com expoente negativo e
entrada inválida: o programa escreve `Erro de execução na linha N: ...` na saída padrão e termina
com código 1.
