# Roteiro da apresentação da Etapa 2: desenvolvimento do compilador Quipo

Compiladores, DC/UFPI, Prof. Glauber Dias Gonçalves.
Dupla: **Maria Eduarda Farias Gomes** e **Pedro Henrique Coelho Mendes**.
Apresentação em **02/12**; entrega do ZIP no SIGAA em 04/12.

A Etapa 2 vale 6,0: seis itens de 1,0 cada (a até f). Os dois precisam estar presentes e saber explicar o compilador inteiro. Por isso cada um deve ensaiar também a parte do outro: o professor pode perguntar a qualquer um "onde isso é feito?".

O compilador segue a **especificação entregue** (a versão de 28 páginas, com `conforme`, `muda`, `garante` e fatias). Situação conferida em 01/12: `python3 testar.py` deu **114 exemplos, 0 falha(s)**, com e sem `clang`. Todos os comandos da seção 3 foram executados; as saídas reais estão em `apresentacao/demo_saidas.txt`.

---

## 0. Antes de entrar na sala (10 minutos antes)

1. Abrir o **Terminal**, aumentar a fonte (`Cmd +` três vezes) e colar o bloco "Preparação" da seção 3. Ele entra na pasta, confere o `python3` e o `clang` e cria os programas curtos da demonstração em `/tmp/quipo_demo`. Assim nada precisa ser digitado ao vivo.
2. Rodar `python3 testar.py` e conferir a última linha: `Total: 114 exemplos, 0 falha(s).`
3. Abrir no editor (VS Code ou outro), uma aba para cada arquivo, nesta ordem (todos em `projeto_final/compilador`): `README.md`, `gramatica/QuipoLexer.g4`, `gramatica/QuipoParser.g4`, `docs/regras.md`, `docs/traducao.md`, `docs/mapa_do_codigo.md`, `quipo.py`, `fase1_lexica.py`, `fase2_sintatica.py`, `fase3_semantica.py`, `fase4_gerador_llvm.py`, `ambiente_execucao.c`, `tipos.py`.
4. Deixar aberto, para o plano B, o arquivo `apresentacao/demo_saidas.txt` (saída real de todos os comandos).
5. Cuidado com o zsh do macOS: no terminal interativo, `#` **não** é comentário. Os comandos da seção 3 não têm comentários na mesma linha; não acrescente.
6. No editor, `Cmd+P` abre arquivo pelo nome e `Cmd+Shift+O` leva à função. No terminal, `grep -n "def conforme" *.py` mostra arquivo e linha de qualquer função. `docs/mapa_do_codigo.md` diz onde cada construção é tratada.
7. O HD externo ("HD duda") já desmontou sozinho uma vez. Conferir com `ls "/Volumes/HD duda"` e ter uma cópia da pasta no disco interno (seção 5).

---

## 1. Divisão do tempo (cerca de 15 minutos)

| Tempo | Quem | Item do enunciado | O que aparece |
|---|---|---|---|
| 0:00–1:00 | Maria Eduarda | abertura | o que é a Quipo e o caminho das fases (README) |
| 1:00–4:00 | Maria Eduarda | **a)** regras léxicas, sintáticas e semânticas | `QuipoLexer.g4`, `QuipoParser.g4`, `docs/regras.md`, `fase3_semantica.py` |
| 4:00–6:30 | Pedro | **b)** tradução da árvore para LLVM IR | `docs/traducao.md`, `fase4_gerador_llvm.py`, IR ao vivo (D4, D5) |
| 6:30–8:30 | Pedro | **c)** linha de comando e README | `quipo.py`, erros na saída padrão (D6), `README.md` |
| 8:30–10:30 | Maria Eduarda | **d)** exemplos iniciantes | D1 (correto) e D7 (erro léxico) |
| 10:30–12:00 | Pedro | **e)** exemplos intermediários | D2 (correto) e D8 (erro sintático) |
| 12:00–14:00 | Maria Eduarda | **f)** exemplos avançados | D3 (correto), D9/D10 (semânticos), D11 (execução) |
| 14:00–15:00 | Pedro | fechamento | D12: `python3 testar.py`, 114 exemplos, 0 falhas |

Se o professor interromper com perguntas, cortar primeiro o D5 (curto-circuito) e o D10; o resto cobre os itens que valem nota.

---

## 2. Roteiro detalhado

O texto entre aspas é a **fala sugerida**: não precisa decorar, mas vale ler em voz alta uma vez com cronômetro.

### 2.1 Abertura (Maria Eduarda, 1 min)

**Mostrar:** `README.md`, o diagrama do começo.

> "Na especificação apresentamos a Quipo, uma linguagem para processamento de dados que junta a segurança do Ada com a parte numérica do Fortran. Hoje mostramos o compilador. Ele lê o programa da entrada padrão e passa por quatro fases: léxica e sintática, com analisadores gerados pelo ANTLR; semântica; e geração de LLVM IR. Se houver erro, escreve o erro com a linha; se não houver, imprime a IR e o clang gera o executável."

### 2.2 Item a) Regras léxicas, sintáticas e semânticas (Maria Eduarda, 3 min)

**Léxico.** Mostrar `gramatica/QuipoLexer.g4`: as palavras reservadas, os fragmentos de letra no fim e os tokens `ERRO_*`.

> "As palavras reservadas não distinguem acento nem maiúscula: cada letra é um fragmento que aceita as variantes, então `até`, `ATE` e `ate` são o mesmo token. A exceção é o `é`, que sem acento se escreve `eh`, porque `e` é um nome livre. No fim do arquivo há tokens que existem só para dar erro com sugestão: `==`, `&&`, `{`, `;`, `%` e notação científica."

**Sintático.** Mostrar `gramatica/QuipoParser.g4`, a parte das expressões.

> "A gramática é a do Apêndice A. A precedência está na cadeia de regras: `ou` chama `e`, que chama `nao`, e assim até `primaria`; cada nível da tabela do item II é uma regra. As comparações têm `?` e não `*`, e por isso `a < b < c` é erro de sintaxe. A quebra de linha é um token, porque encerra a sentença. A análise para no primeiro erro sintático, e o `fase2_sintatica.py` troca a mensagem do ANTLR por uma dica de como escrever na Quipo."

**Semântico.** Mostrar `docs/regras.md`, seção 3, e depois `fase3_semantica.py` (`declaracao`, `compativel`, `conforme`, `argumento_receita`).

> "A análise semântica percorre a árvore uma vez e anota cada nó com o tipo e, quando dá, com o valor calculado. As regras se dividem em escopo, tipos, expressões estáticas (do Ada: estouro ou valor fora da faixa numa conta com constantes já é erro de compilação), atribuição, controle (o `conforme` precisa cobrir todos os valores) e receitas (`muda`, contratos, fatias). Ela não para no primeiro erro: junta todos e mostra em ordem de linha. Uma expressão que já deu erro recebe um tipo especial, que evita erros em cascata."

### 2.3 Item b) Tradução para LLVM IR (Pedro, 2 min 30 s)

**Mostrar:** `docs/traducao.md`, seções 1 e 2. Depois rodar D4 e, se houver tempo, D5.

> "Cada tipo da Quipo tem uma representação: inteiro é `i32`, real é `double`, ficha é um struct, fileira é um array. Uma receita que recebe fileira de qualquer faixa recebe um descritor com o ponteiro do primeiro elemento e os índices; uma fatia é o mesmo descritor com o ponteiro deslocado, sem cópia. Toda conta de inteiros usa a versão com detecção de estouro do LLVM: se estourar, o programa para com a linha, em vez de dar um número errado. O `.e.` e o `.ou.` viram desvios com `phi`: é o curto-circuito. E cada receita recebe a linha da chamada como parâmetro escondido; é por isso que a mensagem do `exige` aponta a linha de quem chamou."

Na IR do D4, apontar: `qp_confere_inteiro(..., i32 1, i32 12, "Mes", i32 2)`, os blocos `e.dir`/`e.fim` com o `phi`, o `linha_chamada` e o `llvm.smul.with.overflow`.

### 2.4 Item c) Linha de comando e README (Pedro, 2 min)

Rodar D6. Mostrar `quipo.py` (`main`) e o `README.md` (seções 1 a 3).

> "Os quatro pontos do item c: o compilador lê o fonte da entrada padrão; se houver erro, escreve o tipo e a linha na saída padrão, não gera nada e termina com código 1; sem erro, imprime a IR e gera o executável; e o README explica a instalação e traz exemplos de erro e de sucesso. Não é preciso instalar nada com pip: o ANTLR e a parte do llvmlite que monta a IR vão junto com o projeto. Só o clang é necessário."

### 2.5 Item d) Exemplos iniciantes (Maria Eduarda, 2 min)

Rodar D1 e D7.

> "O nível iniciante tem declaração, operação, entrada e saída com todos os tipos e operadores. Aqui uma fileira, uma ficha e um tipo com faixa, lidos da entrada, com os operadores aritméticos, relacionais e lógicos. Os erros iniciantes são de símbolo de outra linguagem, de tipo e de faixa, cada um com a sugestão de como escrever."

### 2.6 Item e) Exemplos intermediários (Pedro, 1 min 30 s)

Rodar D2 e D8.

> "O intermediário tem atribuição, condicional e repetição: lê números até a entrada acabar, classifica com `quando` e `contrario quando`, percorre de trás para frente com `pulando -1`, usa o `conforme` com e sem `contrario` e encerra um laço com `basta quando`."

### 2.7 Item f) Exemplos avançados (Maria Eduarda, 2 min)

Rodar D3, D9 (ou D10) e D11.

> "O avançado tem receitas com tipos básicos e derivados, escopo local e global: uma fileira de fichas ordenada por uma receita com `muda`, uma receita que devolve tipo com faixa, recursão com `exige` e `garante`, uma global alterada por receita e uma fatia passada como argumento. Os erros semânticos de receita são número e tipo de argumento, parâmetro só de leitura, receita sem `devolva`. E os erros de execução param o programa com a linha, como no Ada."

### 2.8 Fechamento (Pedro, 1 min)

Rodar D12.

> "São 114 exemplos com a saída conferida: os de vocês três níveis, os 23 programas da especificação e programas de teste como ordenação, busca binária e matriz. Também testamos o compilador com milhares de programas alterados ao acaso: ele sempre responde com um erro com a linha ou com um programa correto. Obrigado."

---

## 3. Comandos de demonstração (copiar e colar no Terminal do macOS)

Colar um bloco de cada vez.

### Preparação (antes da apresentação)

Trocar o caminho do `cd` pelo lugar onde está o repositório.

```
cd "/Volumes/HD duda/analisador/projeto_final/compilador"
python3 --version
clang --version | head -1
D=/tmp/quipo_demo && mkdir -p $D
```

Programas curtos das demonstrações (colar o bloco inteiro):

```
cat > $D/mini.qpo <<'FIM'
tipo Mes é inteiro 1 até 12
m é Mes vale pegue_inteiro[]
receita dobro usa n é inteiro dá inteiro exige n >= 0 <<
    devolva n * 2
>>
quando m > 6 .e. dobro[m] < 20 << mostre["segundo semestre"] >>
FIM
cat > $D/varios.qpo <<'FIM'
v é fileira 1 até 3 de real
v@4 recebe 1.0
quando 3 << mostre[1] >>
FIM
cat > $D/quadrados.qpo <<'FIM'
v é fileira 1 até 10 de inteiro
conte i em 1 até 10 <<
    v@i recebe i * i
>>
conte i em 1 até 10 <<
    exiba[v@i, " "]
>>
mostre[]
mostre["Soma: ", soma_de[v], "  Média: ", media_de[v]]
FIM
ls $D
```

Se o terminal for fechado, basta repetir o `cd ...` e o `D=/tmp/quipo_demo`.

### D1. Iniciante, correto: todos os tipos e operadores (item d)

```
cat exemplos/iniciante/ok/08_todos_os_tipos_e_operadores.qpo
./quipo -o $D/tipos < exemplos/iniciante/ok/08_todos_os_tipos_e_operadores.qpo > /dev/null; echo "código: $?"
$D/tipos < exemplos/iniciante/ok/08_todos_os_tipos_e_operadores.in
```

### D2. Intermediário, correto: leitura até acabar, conforme e basta (item e)

```
cat exemplos/intermediario/ok/08_leitura_conforme_e_basta.qpo
./quipo -o $D/inter < exemplos/intermediario/ok/08_leitura_conforme_e_basta.qpo > /dev/null; echo "código: $?"
$D/inter < exemplos/intermediario/ok/08_leitura_conforme_e_basta.in
```

### D3. Avançado, correto: turma, muda, contratos e fatia (item f)

```
cat exemplos/avancado/ok/10_turma_muda_contratos_e_fatia.qpo
./quipo -o $D/turma < exemplos/avancado/ok/10_turma_muda_contratos_e_fatia.qpo > /dev/null; echo "código: $?"
$D/turma < exemplos/avancado/ok/10_turma_muda_contratos_e_fatia.in
```

### D4. A IR impressa pelo compilador (itens b e c.III)

```
./quipo -o $D/mini < $D/mini.qpo | less
echo 7 | $D/mini
echo 13 | $D/mini
```

(`q` sai do `less`.) Com 7, mostra "segundo semestre"; com 13, para com "valor 13 fora da faixa 1 até 12 do tipo 'Mes'".

### D5. Curto-circuito do `.e.` (item b, opcional)

```
grep -n "e.dir\|e.fim\|phi" $D/mini.ll
```

### D6. Erros vão para a saída padrão, com código 1 (item c.II)

```
./quipo < exemplos/iniciante/erro/01_lexico_operador_porcento.qpo > $D/saida.txt; echo "código: $?"
cat $D/saida.txt
```

### D7. Erro léxico (item d)

```
cat exemplos/intermediario/erro/01_lexico_e_comercial.qpo
./quipo < exemplos/intermediario/erro/01_lexico_e_comercial.qpo
```

### D8. Erro sintático (item e)

```
cat exemplos/intermediario/erro/04_sintatico_contrario_sem_quando.qpo
./quipo < exemplos/intermediario/erro/04_sintatico_contrario_sem_quando.qpo
./quipo < exemplos/intermediario/erro/16_sintatico_if_de_outra_linguagem.qpo
```

### D9. Erro semântico (item f)

```
cat exemplos/avancado/erro/22_semantico_varios_erros.qpo
./quipo < exemplos/avancado/erro/22_semantico_varios_erros.qpo
```

### D10. Vários erros semânticos de uma vez

```
./quipo < $D/varios.qpo
./quipo < exemplos/intermediario/erro/15_semantico_varios_erros.qpo
```

### D11. Erros de execução

```
./quipo -o $D/fat < exemplos/avancado/ok/08_erro_execucao_exigencia.qpo > /dev/null
$D/fat < exemplos/avancado/ok/08_erro_execucao_exigencia.in; echo "código: $?"
./quipo -o $D/ind < exemplos/intermediario/ok/09_erro_execucao_indice.qpo > /dev/null
$D/ind; echo "código: $?"
```

### D12. Todos os testes

```
python3 testar.py
```

Última linha: `Total: 114 exemplos, 0 falha(s).`

### D13. Programa pronto para "faça um programa que..."

```
./quipo -o $D/quadrados < $D/quadrados.qpo > /dev/null; echo "código: $?"
$D/quadrados
```

---

## 4. Se o professor passar um programa na hora

É provável. O compilador foi preparado para isso:

- **Nunca quebra com rastro do Python.** Foi testado com 7.500 programas alterados ao acaso (tokens apagados, trocados ou duplicados): todos deram erro com a linha ou um programa que o LLVM aceita. Se algo inesperado acontecer, ele escreve `Erro interno do compilador: ...` e sai com código 2.
- **Programas típicos de aula** (ordenação, busca binária, matriz numa fileira, recursão com fatias, fichas com `muda`, formatação de reais) estão em `exemplos/` com a saída conferida.
- **Casos extremos conferidos:** 300 parênteses aninhados, 150 blocos encaixados, programa vazio, arquivo com fim de linha do Windows, palavras em maiúsculas, fileira local de 2 milhões de posições (vai para o heap) e recursão sem fim (para com "pilha esgotada", sem falha de segmentação).

### Como fazer na hora

1. Escrever num arquivo, sem digitar no terminal linha por linha:
   ```
   cat > $D/prof.qpo <<'FIM'
   ```
   colar ou digitar o programa e terminar com uma linha só com `FIM`.
2. Compilar e rodar:
   ```
   ./quipo -o $D/prof < $D/prof.qpo > /dev/null && $D/prof
   ```
   Se o programa lê dados, digitar a entrada e terminar com `Ctrl+D`, ou: `echo "1 2 3" | $D/prof`.
3. Para mostrar a IR: `less $D/prof.ll`.

### O que o professor pode tentar, e o que acontece

| Ele escreve | O compilador responde |
|---|---|
| sintaxe de C/Python (`x = 5`, `if`, `print(x)`, `v[1]`, `{ }`, `;`, `&&`, `%`) | erro léxico ou sintático com a forma certa da Quipo |
| variável não declarada, nome repetido, real em inteiro, texto + número | erro semântico com a linha (todos de uma vez) |
| receita chamada antes de declarada, argumento errado, parâmetro alterado sem `muda` | erro semântico, com a sugestão |
| `conforme` sem cobrir tudo, `conte` de 10 até 1 sem `pulando -1` | erro semântico (regras do Ada) |
| `50000 * 50000`, `1 / 0`, `v@11` numa fileira de 1 até 10, com números fixos | erro de **compilação** (expressão estática) |
| o mesmo com valores lidos da entrada | erro de **execução** com a linha |
| recursão sem caso base | `Erro de execução: pilha esgotada` |
| laço que nunca termina (`durante verdade` sem `basta`) | o programa roda para sempre, como em qualquer linguagem: `Ctrl+C` |

Se um erro de compilação aparecer num programa que vocês achavam certo, **leiam a mensagem em voz alta**: ela diz a regra da especificação que o programa quebrou (por exemplo, a variável do `conte` não recebe atribuição; parâmetro sem `muda` é só leitura). Isso mostra o compilador funcionando.

---

## 5. Perguntas prováveis do professor

### Ferramentas e estrutura

**"Por que Python e ANTLR?"** O ANTLR gera o léxico e o sintático a partir da gramática, que é a mesma da especificação. O Python deixa a análise semântica curta e legível.

**"Como a IR vira executável?"** `clang -O0 programa.ll ambiente_execucao.c -lm -o programa`. Sem clang, o LLVM do llvmlite (`pip install llvmlite`) gera o objeto e o `cc` liga.

**"A IR é montada como texto?"** Com o `IRBuilder` do llvmlite (a parte `ir`, que é Python puro e vai em `vendor/`). Ele cuida de nomes, tipos e blocos; o texto impresso é o do módulo.

**"Por que uma biblioteca em C?"** Para o que seria longo em IR: ler e validar uma palavra da entrada, formatar números e escrever as mensagens de erro de execução. Contas, controle de fluxo, verificações de faixa e de estouro e chamadas estão todos na IR.

### Front-end

**"Como funcionam os erros com sugestão?"** Os símbolos de outras linguagens são tokens de erro no léxico. No sintático, o tratador olha o token que falhou e os vizinhos: `=` depois de um nome vira "use recebe", `if` vira "use quando", `(` depois de um nome vira "chamadas usam colchetes".

**"Por que o sintático para no primeiro erro e o semântico mostra todos?"** Depois de um erro de sintaxe a árvore fica incompleta, e o que viesse depois seria ruído. O semântico trabalha sobre uma árvore completa e marca com um tipo de erro o que já falhou, para não acusar o mesmo problema duas vezes.

**"Como o compilador sabe que uma expressão é estática?"** Cada nó recebe `est`, o valor calculado, quando é feito só de literais, constantes e contas. A conta usa as mesmas regras da execução (32 bits, `quociente` truncando em direção a zero). Na geração, um nó com `est` vira constante.

**"Como o `conforme` confere se cobre tudo?"** Os valores dos `sendo` são calculados na compilação. Dois que se cruzam são erro. Sem `contrario`, as faixas são ordenadas e o compilador confere se preenchem do limite inferior ao superior do tipo.

### Back-end

**"Como uma receita recebe fileiras de qualquer faixa?"** Toda fileira passada a uma receita vira um descritor `{ponteiro do primeiro elemento, primeiro índice, último índice}`. A fatia é o mesmo descritor deslocado. Sem cópia; `primeiro_indice[v]` só lê o campo.

**"Como funciona o `muda`?"** O parâmetro recebe o endereço (`i32*`, `double*`...) em vez do valor. Fichas e fileiras já vão por referência; sem `muda`, quem impede a escrita é a análise semântica.

**"Por que as locais ficam no bloco de entrada?"** Um `alloca` dentro de um laço aumentaria a pilha a cada volta. No bloco de entrada, o espaço é reservado uma vez por chamada, e a declaração dentro do laço só refaz a inicialização. Fileiras locais grandes (acima de 256 KB) vão para o heap.

**"O `conte` pode estourar no último passo?"** Não. O avanço usa `sadd.with.overflow`; se estourar, o laço termina. `conte i em 2147483646 até 2147483647` funciona.

**"E o `quociente` por −1?"** O `sdiv` do LLVM falha com −2147483648 / −1. A biblioteca trata o −1 à parte: `quociente` acusa estouro e `resto` dá 0.

### Conceitos (livro do Aho)

**Léxica e sintática: por que separar?** A léxica agrupa caracteres em tokens com expressões regulares (autômatos finitos); a sintática confere a estrutura com uma gramática livre de contexto (autômato de pilha). Separar simplifica as duas e isola espaços, comentários e acentos. Aho, 3.1.

**Que tipo de analisador o ANTLR gera?** Descendente, por descida recursiva: cada regra vira um método. O ANTLR 4 usa ALL(*), um LL adaptativo. A gramática não tem recursão à esquerda (a escada de precedência usa repetição `*`). Aho, 4.4.

**Diferença para LR?** O LR (yacc/bison) é ascendente: empilha e reduz; aceita recursão à esquerda e uma classe maior de gramáticas. Aho, 4.5 a 4.7.

**Tradução dirigida pela sintaxe no projeto?** Atributos nos nós: na fase 3, o tipo (`ctx.t`) e o valor estático (`ctx.est`) são **sintetizados** (dos filhos para o pai); o escopo atual, a receita atual e o tipo sobre o qual age um seletor fazem o papel de atributos **herdados**. A fase 4 é um esquema de tradução: cada nó emite as instruções da tabela de `docs/traducao.md`. Aho, cap. 5 e 6.4 a 6.6.

**Três endereços e SSA?** O LLVM IR é código de três endereços tipado em SSA: cada registrador recebe valor uma vez. As variáveis da Quipo mudam, por isso ficam em memória (`alloca`/`load`/`store`); o `phi` aparece no curto-circuito do `.e.`/`.ou.` e nos laços de inicialização de fileiras. Com otimização, o mem2reg do LLVM promoveria as `alloca` para registradores; usamos `-O0`. Aho, 6.2.

**Registro de ativação?** A área de uma chamada: parâmetros, locais, retorno. Cada `alloca` do bloco de entrada reserva espaço nele; o LLVM monta o quadro de pilha. Por isso a recursão funciona: cada chamada tem as suas variáveis. Globais ficam na área estática (`@qg_nome`). Aho, 7.1 e 7.2.

**Backpatching?** Não foi preciso: os blocos de destino (`conte.fim`, `fim.quando`) são criados como objetos antes de os desvios serem emitidos, e o LLVM aceita referência a um bloco que aparece depois. Aho, 6.7.

**Conversão de tipos?** Só a de alargamento, inteiro → real, com `sitofp`. Real → inteiro só explicitamente, com `inteiro_de`/`arredonde`. Aho, 6.5.2.

**Por que código intermediário?** Separa a parte que depende da linguagem da que depende da máquina: o mesmo `.ll` serve para ARM (Mac M) e x86. Aho, 1.2.

---

## 6. Plano B

**Se o clang falhar** ("não foi encontrado o clang" depois de uma atualização do macOS):
- Os erros léxicos, sintáticos e semânticos (D6 a D10) **não dependem do clang**.
- Conferir antes: `xcrun --find clang` deve mostrar `/Library/Developer/CommandLineTools/usr/bin/clang`. Se não, `xcode-select --install` (leva minutos; fazer em casa).
- Alternativa: `python3 -m pip install --user llvmlite`. Sem clang, o compilador passa a usar o LLVM do llvmlite e o `cc`.

**Se o `python3` do Homebrew falhar**, usar o do sistema: `/usr/bin/python3 quipo.py -o $D/quadrados < $D/quadrados.qpo > /dev/null && $D/quadrados`.

**Se o HD externo não montar**, copiar antes a pasta para o disco interno:
```
cp -R "/Volumes/HD duda/analisador/projeto_final/compilador" ~/Desktop/compilador_quipo
cd ~/Desktop/compilador_quipo && python3 testar.py
```
Ter também o ZIP da entrega (`projeto_final/quipo_etapa2.zip`) no pendrive ou na nuvem.

**Se o terminal inteiro falhar:** abrir `apresentacao/demo_saidas.txt` (saída real de cada comando) e mostrar no editor os pares `.qpo`/`.esperado` de `exemplos/`; o `.esperado` de `erro/` é exatamente o que o compilador imprime.
