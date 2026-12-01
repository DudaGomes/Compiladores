# Análise de requisitos: Projeto Final de Compiladores (UFPI, Prof. Glauber)

Fontes lidas: `/Volumes/HD duda/analisador/trabalho_final_2026_2_v1.pdf` (2 páginas), `/Volumes/HD duda/analisador/tarefa07/gramatica/LinguagemLexer.g4` e `/Volumes/HD duda/analisador/tarefa07/gramatica/LinguagemParser.g4`.
Ambiente conferido: Apple clang 21.0.0 (arm64-apple-darwin25.6.0), Java 21 (Homebrew), Python 3 (Homebrew). No disco só existe a pasta `tarefa07/gramatica`: **o código Python da T07 (semântico, gerador de LLVM, main) não está aqui.**

Hoje é sábado, 28/11. As datas caem assim: 30/11 segunda, 01/12 terça, 03/12 quinta, 04/12 sexta, 08/12 terça, 10/12 quinta, 11/12 sexta.

---

## (1) Checklist completo do enunciado

### Regras gerais
- [ ] A linguagem tem **sintaxe própria ou mistura de linguagens existentes**.
- [ ] Ela precisa ser **fácil de uma LLM aprender**.
- [ ] O domínio é **processamento de dados**: ler números e textos, guardar em vetores, acumular, comparar e imprimir.
- [ ] Trabalho individual ou em dupla. **Quem da dupla faltar no dia agendado perde metade da nota daquela apresentação.** Os dois precisam estar presentes em 01 ou 03/12 e em 08 ou 10/12, e os dois precisam saber explicar o compilador inteiro.
- [ ] Notas: especificação 2,0, desenvolvimento 6,0 e aplicação 2,0.
- [ ] O cabeçalho do PDF diz "2025.2" e "Especificação **Versão 1**". Pode sair uma versão nova, então vale acompanhar o SIGAA.

### Etapa 1: Especificação (2,0 = 5 itens × 0,4). Entrega no SIGAA até 30/11 às 23:59
O enunciado diz para "apresentar ao professor ou monitores" e depois corrigir o que for apontado e submeter o documento.
- [ ] **I. Tipos (0,4)**: declarar pelo menos **inteiro, real, string, vetor e registro (ou classe)**, cada um com exemplo. A palavra "pelo menos" deixa bool como extra opcional, mas ele faz falta para os operadores lógicos.
- [ ] **II. Operadores (0,4)**: aritméticos e lógicos, **unários e binários**, e a **tabela de precedência** (com associatividade), com exemplos. É preciso ter pelo menos menos unário, "não" lógico, + − * /, "e", "ou" e os relacionais.
- [ ] **III. Funções nativas (0,4)**: **entrada** (leitura), **saída** (impressão) e "outras utilidades", com exemplos.
- [ ] **IV. Sentenças (0,4)**: **atribuição**, **controle** (condicional e, por causa do item 3.2e, também **repetição**) e **chamada de função**, com exemplos.
- [ ] **V. Funções (0,4)**: declaração de função com **variável local**, **variável global** e **constante**, com exemplos.
- [ ] **Critério de nota**: quanto mais diferente das linguagens clássicas, maior a nota. **Penalidade de 0,2 a cada vez que se observar a mesma sintaxe de linguagem conhecida repetida em mais de um item.**
- [ ] O documento precisa trazer exemplos em todos os itens. Se não houver exemplo, o item não pontua.
- [ ] O que o professor ou o monitor apontar na apresentação precisa ser corrigido e incorporado ao documento.
- [ ] Na prática, o documento também vai ser o **prompt usado para ensinar a LLM** na etapa 3. Então ele precisa se sustentar sozinho e não pode ter ambiguidade.

### Etapa 2: Desenvolvimento (6,0 = 6 itens × 1,0). Apresentação em 01 ou 03/12, entrega no SIGAA em 04/12 em **ZIP**
- [ ] **a) Regras léxicas, sintáticas e semânticas (1,0)**: mostrar as gramáticas `.g4` e a lista escrita das regras semânticas (tipos, escopo, constantes, aridade, retorno etc.).
- [ ] **b) Regras de tradução da AST para IR (1,0)**: só valem **LLVM ou Jasmin**. Precisa de um esquema de tradução documentado: para cada construção, qual IR é gerado (como nas seções 6.4, 6.6 e 6.9 do Aho).
- [ ] **c) Linha de comando (1,0)**, que tem quatro subitens fáceis de perder:
  - [ ] **I. O compilador lê o código-fonte da ENTRADA PADRÃO**, não de um arquivo passado como argumento. Exemplo: `python3 compilador.py < prog.xyz`.
  - [ ] **II. Erros vão para a SAÍDA PADRÃO** (stdout, **não** stderr), dizendo **o tipo do erro (léxico, sintático ou semântico) e a LINHA**. O tratamento padrão do ANTLR escreve em stderr e não diferencia léxico de sintático, então é preciso trocar os *ErrorListeners* do lexer e do parser.
  - [ ] **III. Sem erro, o compilador gera o executável no SO a partir da IR E imprime a IR** na saída padrão. O próprio compilador chama o `clang`.
  - [ ] **IV. README** explicando como instalar os pré-requisitos (Python e versão, runtime do ANTLR, clang/Xcode CLT, e Java só se for regenerar o parser) e como executar, **com exemplos de código com erro e com sucesso**.
- [ ] **d) Exemplos INICIANTES, de erro E de acerto (1,0)**: declaração, operação, **entrada e saída**, cobrindo **todos os operadores** e **todos os tipos básicos e derivados suportados**. Atenção: se um operador ou tipo estiver na especificação e não aparecer aqui, isso é falha.
- [ ] **e) Exemplos INTERMEDIÁRIOS, de erro E de acerto (1,0)**: atribuição, **condicional** e **repetição**.
- [ ] **f) Exemplos AVANÇADOS, de erro E de acerto (1,0)**: funções com **tipos básicos E derivados** (vetor e registro como parâmetro) em **escopo local e global**.
- [ ] Cada nível deve ter pelo menos um exemplo de erro **léxico**, um **sintático** e um **semântico**, além dos de acerto, com a saída esperada registrada.
- [ ] O que for apontado na apresentação precisa ser corrigido antes da entrega de 04/12.
- [ ] O ZIP leva fonte, gramáticas, parser gerado, runtime, README, exemplos e scripts de teste.

### Etapa 3: Aplicação (2,0). Apresentação em 08 ou 10/12, PDF no SIGAA em 11/12
- [ ] **a)** Ensinar a linguagem à LLM **usando a especificação**.
- [ ] **b)** Propor **3 algoritmos com stdin/stdout** e pedir que a LLM escreva o código. Os exemplos do enunciado são média de 10 números, maior entre 20 números e 15 termos de Fibonacci.
- [ ] **c)** Compilar os códigos no nosso compilador e executar no SO.
- [ ] **Nota**: cada algoritmo vale 1,0 (o texto diz "total") se **compilar e executar corretamente**. Há −0,2 por erro de compilação e **zero se a compilação falhar**.
  - A conta não fecha: são 3 × 1,0 = 3,0, mas a etapa vale 2,0. Ver ambiguidade A15.
- [ ] **PDF** com os **prompts usados**, o **comando de compilação** e o **comando de execução** de cada algoritmo. Vale incluir também a entrada de teste, a saída obtida e a IR ou um print da tela.
- [ ] Para a média de 10 números funcionar é preciso: ler real, dividir real e **imprimir real num formato previsível**. Para o maior entre 20: laço, vetor ou acumulador e comparação. Para Fibonacci: laço e inteiros.

### Detalhes fáceis de perder
- Erros na **stdout** (não stderr), sempre com a **linha**.
- A IR é impressa **só quando não há erro**, e o executável também só é gerado nesse caso.
- Fonte vem da **stdin**. Não pode exigir caminho de arquivo como argumento obrigatório.
- Exemplos de **erro E de acerto** nos **três** níveis.
- "Todos os operadores": tudo que for prometido na especificação precisa aparecer nos exemplos iniciantes. **Prometer pouco e cobrir tudo** é melhor do que prometer muito.
- A **repetição** é exigida no item e), e a T07 não tinha laço.
- **Funções com tipo derivado** são exigidas no item f), e a T07 só aceitava parâmetro e retorno de tipo básico (`parametro : tipoBase ID`).
- A especificação entregue em 30/11 **amarra** o resto do projeto: mudar a linguagem depois cria divergência com o documento que a LLM vai ler.

---

## (2) Ambiguidades para decidir ou perguntar ao professor

| # | Ambiguidade | Recomendação |
|---|---|---|
| A1 | **Quando a especificação é apresentada?** O enunciado fala em "apresentar" e depois "submeter em 30/11", mas só marca datas para o desenvolvimento e a aplicação. | Perguntar se a apresentação é em aula antes do dia 30 ou junto com o desenvolvimento em 01 ou 03/12. Submeter em 30/11 de qualquer jeito. |
| A2 | **Como entender a penalidade de 0,2.** Leitura provável: usar sintaxe da linguagem X num item é aceitável, mas usar sintaxe da mesma X em outro item é penalizado (ex.: tipos estilo C **e** função estilo C). Outra leitura: qualquer sintaxe conhecida em dois itens. | Montar uma **tabela "item → inspiração"** no documento, mostrando que cada item usa uma fonte diferente ou sintaxe própria. Perguntar se + − * / e < > contam como "sintaxe de linguagem" ou como notação matemática. |
| A3 | **"Registro ou classe"** | Só **registro**. Classe traz métodos, `this` e vtable, sem ganho de nota. |
| A4 | **Bool conta como tipo básico?** E char? | Ter `logico` (bool), que os operadores lógicos precisam. Sem char. |
| A5 | **O que é "operador lógico"?** Só e/ou/não, ou também os relacionais? | Documentar os dois grupos separados: relacionais e lógicos (e, ou, não). |
| A6 | **Como a IR impressa convive com a saída do programa.** O compilador imprime a IR. O programa é um executável à parte e só imprime quando alguém o roda. | **O compilador não executa o programa.** Fluxo em dois comandos: `python3 compilador.py < prog.x` (imprime a IR e gera `./programa`), depois `./programa < entrada.txt`. Assim a IR nunca se mistura com a saída do algoritmo. Confirmar com o professor. |
| A7 | **A stdin do compilador conflita com a stdin do programa?** Só conflita se o compilador rodar o executável, porque a stdin dele já foi consumida pelo fonte. | Resolvido pela A6: são processos e redirecionamentos diferentes. Escrever isso no README. |
| A8 | **Nome e local do executável**, já que o fonte vem da stdin e não há nome de arquivo para derivar. | Padrão `./programa` (ou `a.out`), com uma opção `-o nome`. Documentar no README. |
| A9 | **Mostrar só o primeiro erro ou todos?** O enunciado fala em "o erro... e a linha", no singular. | Léxico/sintático: parar no primeiro (ou listar todos os que o ANTLR achar). Semântico: listar todos, usando o tipo `erro` da T07 para evitar cascata. Formato fixo, por exemplo `Erro semântico na linha 7: variável 'x' não declarada`. Código de saída diferente de zero quando há erro. |
| A10 | **O compilador precisa chamar o clang sozinho?** "Gerar executável a partir da IR" sugere que sim. | Sim: o compilador grava `.ll` e roda `clang programa.ll -o programa`. |
| A11 | **Pode ligar com um runtime em C?** Concatenação, leitura de linha e formato de real ficariam bem mais fáceis assim. | Perguntar. Plano seguro: um **prelúdio escrito em LLVM IR** emitido junto com todo programa, chamando só a libc (printf, scanf, malloc, strlen, strcpy, strcat, strcmp). Tudo continua "a partir da IR". |
| A12 | **Escopo de bloco.** O enunciado pede "local e global", sem falar em escopo dentro de if/laço. A T07 não criava escopo no if. | Só dois níveis: global e função. Declaração dentro de bloco de if/laço é proibida, ou vale para a função inteira. Documentar. |
| A13 | **Constante**: só global, ou também local? Valor literal ou expressão? | Constante global ou local, inicializada **só com literal**. Atribuir a ela é erro semântico. |
| A14 | **Tamanho de vetor**: fixo ou dinâmico? Multidimensional? Vetor de string ou de registro? | Tamanho fixo e conhecido na compilação. 1-D é obrigatório (a T07 já fazia N-D, pode manter). Vetor de int, real e string. Vetor de registro só se der tempo. |
| A15 | **Nota da aplicação**: 3 × 1,0 dá mais do que 2,0. E o que é um "erro de compilação" (cada mensagem, cada rodada de correção)? Pode reenviar o erro para a LLM corrigir? Pode corrigir à mão? Qual LLM? Precisa ser ao vivo? | Perguntar. Plano: aceitar só código da LLM, permitir que ela corrija a partir da mensagem de erro do compilador, e registrar cada rodada no PDF. |
| A16 | **O que é "executar corretamente"?** Formato da saída, mensagens de prompt, separador da entrada. | Fixar no documento: entrada com valores separados por espaço ou quebra de linha, e saída num formato bem definido (ver o risco do real na seção 5). |
| A17 | **Quantas "outras utilidades" nativas?** | De 4 a 6, todas usadas nos exemplos (ver seção 5). |
| A18 | **Linguagem do compilador**: Python serve, ou "executável" vale também para o compilador? | Python com ANTLR serve (mesmo arranjo da T07). Um script `./compilar` deixa a chamada curta. |
| A19 | **Data de apresentação (01 ou 03/12)** | **Pedir 03/12**: são dois dias de implementação a mais. |
| A20 | **Literal real com vírgula decimal** (3,14), mais natural em português. | **Não usar**: conflita com a vírgula que separa argumentos, e a LLM vai escrever `3.14` de qualquer jeito. Usar ponto. |

---

## (3) O que da T07 dá para reaproveitar e o que é novo

### Alerta técnico sobre os arquivos da T07
1. As duas gramáticas têm uma linha que começa com `#`, e em ANTLR4 `#` **não é comentário**. É o marcador de rótulo de alternativa. São elas: `LinguagemLexer.g4:44` (`#ANTLR pega o lexema mais longo...`) e `LinguagemParser.g4:45` (`#pode ser int ou bool...`). É bem provável que o ANTLR rejeite as gramáticas como estão. **Trocar por `//` antes de reaproveitar.**
2. **O código Python da T07 não está neste disco** (nem `semantico.py`, nem o gerador, nem a pasta `gerado/`, nem o runtime). Recuperar com a dupla ou em outra máquina **hoje**. Sem ele, a etapa 2 começa do zero.
3. O clang da máquina é o **21**, que só aceita **ponteiros opacos** (`ptr`). IR com `i8*` ou `i32*` não compila. Conferir se o gerador da T07 já usa `ptr`.

### Dá para reaproveitar (adaptando a sintaxe)
- A **arquitetura**: ANTLR4 com alvo Python, Visitor, semântica em duas passadas (assinaturas primeiro, para chamar antes de declarar), tabelas de símbolos encadeadas, tipo `erro` contra cascata, LLVM em texto e clang.
- O **léxico**: a ordem que dá prioridade às palavras reservadas sobre ID, a regra do maior lexema, `NEWLINE` como separador de sentenças (uma sentença por linha) e comentários com `#` descartados.
- **Expressões**: um nível de regra por precedência, relacionais **não associativos** (`a < b < c` é erro) e unários recursivos. É só acrescentar os níveis de `ou` e `e` abaixo da igualdade.
- **Vetores**: `dimensoes`, acesso `L[E]`, `getelementptr` e cálculo de endereço (Aho, 6.4).
- **Registros**: `struct` no LLVM, acesso `L.campo` por GEP com índice de campo, campos separados por `;` ou quebra de linha.
- **Funções**: declaração, parâmetros, chamada, `return`, checagem de aridade e de tipo dos argumentos, nativa pré-declarada na tabela global (como o `print`).
- **Condicional**: geração de blocos básicos, `br` e rótulos. É a mesma base de que o laço e o curto-circuito precisam.
- **Globais**: a T07 já aceitava `declVariaveis` como item global.

### É novo (e onde dói)
| Recurso | Léxico/Sintático | Semântico | LLVM |
|---|---|---|---|
| **real** | literal `[0-9]+'.'[0-9]+`, palavra do tipo | promoção int→real em expressão mista (Aho 6.5.2), sem estreitamento implícito | `double`, `fadd/fsub/fmul/fdiv`, `fcmp`, `fneg`, `sitofp/fptosi` |
| **string** | literal entre aspas, escapes `\n \" \\` | concatenação e comparação só entre strings | constantes globais `[N x i8]`, `ptr`, concatenação com malloc+strcpy+strcat, comparação com `strcmp` |
| **laço** | condicional (enquanto) e **contado** (de/até) | tipo da condição = lógico, variável de controle inteira | blocos cond/corpo/inc/fim, `br` |
| **entrada** | nativas de leitura **tipadas** | tipo do destino | `scanf(" %d")`, `scanf(" %lf")`, `scanf(" %255s")` num buffer alocado |
| **e/ou/não** | palavras ou símbolos próprios | operandos lógicos | **curto-circuito** com blocos e `phi` (ou `alloca` temporária) |
| **constantes** | palavra-chave própria | proibir atribuição, exigir inicializador literal | literal inline ou `constant` global |
| **local × global** | já existe | ocultação (local esconde global), regra de escopo documentada | `@g = global ... zeroinitializer` × `alloca` **no bloco de entrada** da função |
| **blocos no if/laço** | a T07 só aceitava **uma** sentença no `ramo` | — | — |
| **senão-se** | opcional | — | encadeamento de blocos |
| **procedimento sem retorno** | a T07 não tinha `void` | chamada como sentença, sem uso em expressão | `ret void` |
| **parâmetro derivado** | `parametro` precisa aceitar vetor e registro | passagem **por referência**, checagem de tipo e tamanho | parâmetro `ptr` |
| **ponto de entrada** | a T07 não tinha sentença no topo | decidir: bloco principal com palavra própria, ou sentenças no topo | `define i32 @main()` |
| **erros na stdout com linha e tipo** | ErrorListener próprio no lexer **e** outro no parser | `ctx.start.line` | — |
| **impressão de bool** | — | — | `select` entre as strings "verdadeiro" e "falso" |

---

## (4) A tensão central: "diferente das linguagens clássicas" × "fácil para a LLM"

**O conflito**: a nota da especificação sobe com a novidade (e cai 0,2 por sintaxe conhecida repetida). A nota da aplicação sobe quando a LLM acerta de primeira, e a LLM acerta mais o que se parece com Python, C ou JS. Uma linguagem exótica demais faz perder pontos na etapa 3. Uma linguagem familiar demais faz perder na etapa 1.

**Princípio para equilibrar**: **a forma é nova, a estrutura é familiar.**
- **Pode ser diferente** (é só superfície, e a LLM aprende com poucos exemplos): palavras-chave (em português e inventadas, mas que **sejam palavras com sentido**), delimitadores de bloco (palavras de abertura e fechamento em vez de `{}`), forma da atribuição (uma seta ou um verbo), ordem da declaração (nome antes do tipo, ou tipo depois), marca de constante, forma do cabeçalho de função, nomes das nativas.
- **Deve continuar familiar** (mexer aqui faz a LLM errar sem perceber): precedência matemática (* antes de +), parênteses em expressão, índice **começando em 0** (ou em 1, desde que **explicitado e repetido**), aspas para string, ponto decimal, **uma sentença por linha**, divisão com o sentido matemático.
- **Nunca reaproveitar um símbolo conhecido com outro significado.** Por exemplo, `=` como comparação, `+` como "ou", ou `;` com outro papel. A LLM vai usar o sentido antigo.
- **Um único jeito de fazer cada coisa**: sem sinônimos e sem partes opcionais que mudem o sentido. Cada ambiguidade da linguagem vira erro de compilação na etapa 3.
- **Delimitadores de bloco explícitos e diferentes por construção** (ex.: um fechamento próprio para condicional, outro para laço e outro para função). Isso ajuda a LLM a manter o aninhamento e dá mensagens de erro melhores.
- **Evitar cópia de linguagem conhecida, incluindo Portugol/VisuAlg** (muito conhecidos no Brasil; `leia/escreva/fimse` podem ser vistos como "linguagem conhecida"). Inventar vocabulário próprio ou misturar fontes **diferentes em cada item** (ver a tabela da A2).
- **Recursos do domínio como diferencial**: uma leitura tipada que já devolve o valor, um laço contado com faixa **inclusiva e explícita**, nativas de agregação (tamanho, mínimo, máximo, soma de vetor). Isso pontua como novidade e encurta o código que a LLM precisa escrever (menos linhas, menos chance de erro).
- **O documento é o prompt.** Ele deve ter a gramática em EBNF, uma tabela de precedência, uma "cola" com **"NÃO escreva X, escreva Y"** comparando com Python e C, e 3 a 5 programas completos parecidos (mas não iguais) com os da aplicação: ler N valores, acumular, comparar, imprimir.
- **Mensagens de erro feitas para a LLM se corrigir**: dizer o que se esperava (ex.: "esperado 'fim-laço' para fechar o laço da linha 4"). Isso diminui as rodadas de correção que custam 0,2 cada.
- **Validar antes de entregar**: em 29/11, colar o rascunho da especificação numa LLM, pedir os 3 algoritmos e passar o resultado pela gramática ANTLR (TestRig/grun). Se a LLM errar sempre na mesma construção, **mudar a especificação antes de 30/11**.

---

## (5) Riscos técnicos no LLVM e como limitar o escopo sem perder pontos

| Risco | Problema | Recomendação |
|---|---|---|
| **Ponteiros opacos** | clang 21 rejeita `i8*` | Gerar só `ptr`, com `getelementptr` informando o tipo-base. |
| **Strings literais** | o tamanho `[N x i8]` conta **bytes**: acentos em UTF-8 ocupam 2 bytes, e `\n` vira `\0A` | Escapar todo byte que não seja ASCII imprimível como `\XX`, calcular N sobre os bytes UTF-8 e acrescentar `\00`. Testar com "média". |
| **printf com string do usuário** | um `%` dentro da string corrompe a saída | Sempre `printf("%s", s)`, nunca a string como formato. |
| **Concatenação** | precisa de memória dinâmica | Função no prelúdio de IR: `strlen`+`strlen`+1, `malloc`, `strcpy`, `strcat`. Sem `free`: o vazamento é aceitável num programa acadêmico curto. |
| **Comparar strings** | `==` sobre `ptr` compara endereço | Igualdade e desigualdade via `strcmp`. Ordem (`<`) entre strings: proibir ou usar strcmp. Decidir e documentar. |
| **Ler com scanf** | `%d` com entrada "7.5" lê 7 e deixa ".5", e as leituras seguintes quebram. Misturar `scanf` com `fgets` deixa um `\n` sobrando. No EOF o valor fica indefinido. | **Toda leitura por token** com espaço antes do formato (`" %d"`, `" %lf"`, `" %255s"`). **Não ter "ler linha"**, ou seja, string lida não tem espaço (documentar). Variável inicializada com 0 antes de ler. Opcional: checar o retorno do scanf. |
| **Ler string / vetor de string** | o buffer precisa ser novo a cada leitura, senão todos os elementos apontam para o mesmo | `ler_texto` faz `malloc(256)` a cada chamada. Vetor de string é `[N x ptr]`, inicializado com ponteiro para `""`. |
| **int ↔ real** | divisão inteira silenciosa: `soma/10` com soma inteira trunca, que é o **erro clássico da média** | **`/` sempre devolve real** (promove os dois operandos) e há um operador ou palavra **separado para divisão inteira** e outro para resto. Promoção implícita int→real só em expressão mista e na atribuição a real. real→int só por nativa explícita (`fptosi`). Isso também conta como novidade no item II. |
| **Imprimir real** | `%f` imprime `5.500000`, `%g` imprime `5` para 5.0 e usa notação científica para valores grandes | Definir **um** formato padrão no documento (recomendação: **2 casas, `%.2f`**, previsível para média) e uma nativa para escolher as casas usando `printf("%.*f", casas, x)`. Lembrar que varargs de printf exigem `double` (já é o tipo usado). |
| **Divisão por zero** | no ARM64, `sdiv` por zero **não dá trap** e devolve 0. Em real dá inf. | Documentar como "comportamento em tempo de execução". Opcional: checagem com mensagem e `exit(1)`. |
| **Resto** | `srem` com sinal, `frem` em real | Resto só para inteiros (erro semântico com real). |
| **Curto-circuito e/ou** | exige blocos e `phi` | Reaproveitar o gerador do if da T07, com `phi i1` ou um `alloca i1` temporário. |
| **alloca dentro do laço** | o stack cresce a cada iteração | Todas as `alloca` no **bloco de entrada** da função (fazer o percurso de coleta antes). |
| **Vetor como parâmetro** | a cópia por valor de `[N x T]` é cara e confusa | **Por referência** (`ptr`), com tamanho checado pelo tipo na semântica. Registro também por referência. |
| **Retornar derivado** | retornar `struct` ou `array` complica a ABI | **Retorno só de tipos básicos** (int, real, string, lógico) e procedimento sem retorno. O item f) continua atendido pelos **parâmetros** derivados. |
| **Índice fora dos limites** | memória corrompida em silêncio | Opcional: checagem em tempo de execução com mensagem. Se não der tempo, documentar. |
| **Imprimir bool** | printf não tem formato para bool | `select i1` entre as globais "verdadeiro" e "falso". |
| **Variável global** | precisa de inicializador constante | `@g = global i32 0` / `double 0.0` / `ptr @str_vazia` / `zeroinitializer`. |
| **Nativas matemáticas** | `sqrt` e `pow` vêm da libm | No macOS a libm vem junto com o libSystem, então `declare double @sqrt(double)` basta. |

**Escopo enxuto que ainda cobre todos os itens:**
- Tipos: inteiro, real, texto, lógico, vetor 1-D de tamanho fixo (N-D se já funcionar na T07) e registro com campos básicos.
- Sem classe, ponteiro, vetor dinâmico, função aninhada, sobrecarga ou indexação de string.
- Operadores: + − * / (sempre real), divisão inteira, resto, − e + unários, relacionais, e/ou/não, concatenação de texto (se for símbolo próprio, pontua no item II).
- Controle: se / senão-se / senão, laço enquanto e laço contado inclusivo. `parar` é opcional.
- Nativas (de 4 a 6): imprimir (aceita vários argumentos de qualquer tipo básico, mais quebra de linha), ler_inteiro, ler_real, ler_texto, tamanho(vetor), uma conversão real→inteiro, e talvez raiz ou absoluto e casas(real, n).
- Funções: parâmetros básicos e derivados (por referência), retorno básico ou nenhum, recursão (sai de graça).
- Escopo: global e função. Constante global e local, só com literal.
- **Toda funcionalidade prometida precisa ter exemplo de acerto e de erro na etapa 2.** Na dúvida, prometer menos.

---

## (6) Cronograma de 28/11 a 11/12

| Data | Entregas |
|---|---|
| **Sáb 28/11** | Recuperar o código Python da T07. Corrigir as linhas `#` nos `.g4`. Fechar as **decisões de design**: vocabulário, delimitadores, atribuição, declaração, laço, tipos, formato de real, divisão, ponto de entrada. Montar a tabela "item → inspiração". Enviar ao professor as perguntas A1, A2, A6, A11, A15 e A19. |
| **Dom 29/11** | Escrever a especificação: itens I a V com exemplos, tabela de precedência, EBNF, "cola" de diferenças e 3 programas completos. Escrever os `.g4` novos e **validar todos os exemplos do documento com o ANTLR (grun)**. **Teste piloto com LLM**: pedir média, maior e Fibonacci, rodar no parser e ajustar a linguagem onde ela errar. |
| **Seg 30/11** | Revisão final. **Submeter a especificação no SIGAA até 23:59.** Começar o front-end: ErrorListeners na stdout com tipo e linha, e o parser novo. |
| **Ter 01/12** | (Apresentar só se for obrigatório; tentar 03/12.) Semântico: tipos novos, promoção, constantes, escopos, laço, e/ou, nativas. |
| **Qua 02/12** | Back-end: real, string (prelúdio de IR), leitura, impressão, laços, curto-circuito, globais. Depois funções com parâmetros derivados, vetores e registros. Integração com clang e impressão da IR. |
| **Qui 03/12** | Manhã: exemplos d, e, f (erro e acerto em cada nível, cobrindo **todos** os operadores e tipos), um script `testes.sh` que roda todos e confere a saída, e o README. **Apresentação do desenvolvimento.** |
| **Sex 04/12** | Corrigir o que for apontado. Montar o ZIP (fonte, `.g4`, parser gerado, runtime ANTLR, README, exemplos, scripts). **Submeter até 23:59.** |
| **Sáb 05 – Seg 07/12** | Aplicação: montar o prompt de ensino a partir da especificação, rodar os 3 algoritmos várias vezes (e em mais de uma LLM, se possível) e medir a taxa de erro. Corrigir **bugs do compilador**, não a linguagem (mudar a linguagem só se o professor apontar). Preparar as entradas de teste e as saídas esperadas. Rascunhar o PDF. |
| **Ter 08 ou Qui 10/12** | **Apresentação da aplicação** (os dois membros presentes). Ter um plano B gravado ou com logs, caso a LLM se comporte diferente ao vivo. |
| **Sex 11/12** | PDF final: prompts, código gerado, comando de compilação, comando de execução, entrada, saída e rodadas de correção. **Submeter até 23:59.** |

**Decisões que precisam ser fechadas hoje (antes de escrever a especificação):**
1. Ponto de entrada: bloco principal nomeado ou sentenças no topo.
2. Delimitadores de bloco e de sentença (manter NEWLINE como na T07).
3. Forma da declaração: tipo antes ou depois do nome; marca de constante.
4. Forma da atribuição.
5. Laço contado: sintaxe e se a faixa é inclusiva.
6. Semântica da `/` e operador da divisão inteira.
7. Formato padrão de impressão de real.
8. Nomes das nativas de leitura e impressão.
9. Passagem de vetor e registro por referência; retorno só básico.
10. Uma fonte diferente (ou sintaxe própria) para cada item de I a V.