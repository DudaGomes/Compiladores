# Projeto Final de Compiladores: Etapa 3 (Aplicação)

**Linguagem:** Quipo
**Disciplina:** Compiladores, DC/UFPI, Prof. Glauber Dias Gonçalves
**Dupla:** Maria Eduarda Farias Gomes e Pedro Henrique Coelho Mendes
**Data da apresentação:** [08/12 ou 10/12]
**LLM usada:** [nome e versão exata do modelo, por exemplo "Claude ... (claude.ai)"]

> Modelo do relatório. Os trechos entre colchetes são preenchidos no dia da apresentação. Os prompts estão
> em `aplicacao/prompts.md` e são copiados para cá **sem alteração**; as entradas de teste e as saídas
> esperadas estão em `aplicacao/ensaio/`.

---

## 1. Objetivo

O enunciado pede: (a) ensinar a linguagem a uma LLM usando a especificação; (b) propor 3 algoritmos com
entrada e saída padrão e pedir que a LLM escreva o código; (c) compilar os códigos no nosso compilador e
executá-los no sistema operacional. Cada algoritmo pontua se **compilar e executar corretamente**; cada erro
de compilação desconta 0,2 e o algoritmo zera se a compilação não for obtida.

Algoritmos escolhidos (os três sugeridos pelo enunciado):

| # | Nome | O que faz | Recursos da Quipo exercitados |
|---|---|---|---|
| 1 | `media10` | média de 10 números | leitura de real, acumulador, `/` real, saída com 2 casas |
| 2 | `maior20` | maior entre 20 números | laço `conte`, comparação, valor inicial correto do maior |
| 3 | `fibonacci15` | 15 primeiros termos de Fibonacci | leitura de inteiro, laço, aritmética inteira |

## 2. Ambiente

| Item | Versão |
|---|---|
| Sistema operacional | macOS 26.6.2 (arm64) |
| Python (executa o compilador) | 3.14.6 |
| clang (gera o executável a partir do LLVM IR) | Apple clang 21.0.0 |
| Compilador Quipo | `projeto_final/compilador` (entregue na etapa 2) |

Os comandos de compilação e execução abaixo (seções 4 a 6 e o ensaio) partem da pasta
`projeto_final/compilador/`. Entre nela uma única vez, no começo:

```bash
cd "/Volumes/HD duda/analisador/projeto_final/compilador"
```

Só o `conferir.sh` (seção 3.2) pode ser chamado de qualquer pasta. Os blocos de comando não têm
comentários na mesma linha, porque no zsh do macOS o `#` no meio da linha não é comentário.

## 3. Como a linguagem foi ensinada à LLM

O ensino foi feito **só com material escrito**, sem ajuste fino do modelo. Usamos três peças, em camadas:

1. **A especificação oficial** (`especificacao/Especificacao_Quipo.pdf`, 28 páginas), a mesma entregue
   em 30/11. Ela traz o léxico, a gramática, os tipos, a semântica e exemplos de cada item, e termina com
   uma referência rápida (Apêndice D) e um guia rápido para LLMs (Apêndice E). É a fonte da verdade: quando
   o guia e a especificação parecerem divergir, vale a especificação.
2. **O guia para LLM** (`aplicacao/guia_quipo_para_llm.md`). É um resumo operacional da especificação,
   feito a partir dos Apêndices D e E e escrito para um modelo que conhece Python, C, Pascal e Portugol e
   tende a repetir a sintaxe dessas linguagens. Ele tem: regras de ouro; um gabarito de programa (a ordem
   segura das declarações); a referência rápida de cada construção, com exemplo curto (inclusive `muda`,
   `fileira de T`, fatias, `conforme`, `basta quando`, `exige` e `garante`); a tabela **"NÃO escreva →
   escreva"**, com as formas da versão antiga da Quipo e as de outras linguagens; receitas prontas de
   algoritmos comuns (iteração de N elementos, média, maior e menor, Fibonacci, fatorial recursivo,
   ordenação, busca linear e binária, contagem, leitura até acabar, inversão de fileira, tabuada, ficha
   de aluno, validação com tipo com faixa); programas completos com entrada e saída; as **mensagens reais
   do compilador** (de compilação e de execução) com a correção de cada uma; e um **checklist de 19 itens**
   para a LLM revisar o próprio código antes de responder. Todo bloco de código do guia foi compilado e
   executado no nosso compilador, e cada mensagem da tabela foi produzida por um programa de teste.
3. **A skill do Claude** `quipo` (fonte em `aplicacao/skill_quipo/quipo/`, instalada em
   `~/.claude/skills/quipo/` para o Claude Code e empacotada em `aplicacao/quipo-skill.zip` para enviar no
   claude.ai em Configurações → Capacidades → Skills). Ela contém o `SKILL.md`, com as instruções de quando usá-la
   (qualquer pedido "na linguagem Quipo"), o passo a passo (ler o guia, escrever, compilar com
   `projeto_final/compilador/quipo` se houver terminal, revisar com o checklist) e um lembrete das regras, e
   uma cópia idêntica do guia em `references/guia.md`.
   Assim, um pedido como "faça uma iteração de 10 elementos na linguagem Quipo" carrega as regras da
   linguagem automaticamente, sem anexar arquivos.

Na apresentação, para mostrar que o ensino vem da especificação, usamos uma **conversa nova** e enviamos o
prompt de ensino com a especificação e o guia anexados (seção 3.1). [Se a skill também for usada, dizer
em qual momento e com qual LLM.]

### 3.1 Prompt de ensino

Anexos: `Especificacao_Quipo.pdf` e `guia_quipo_para_llm.md`.

```text
Vou te ensinar a Quipo, uma linguagem de programação que nós criamos para a disciplina de
Compiladores. Ela não existe fora deste trabalho, então você não a conhece de antes.

Em anexo estão:
1. Especificacao_Quipo.pdf: a especificação oficial da linguagem (léxico, sintaxe, tipos e
   semântica). Ela é a fonte da verdade.
2. guia_quipo_para_llm.md: um guia resumido com as regras de ouro, um gabarito de programa, a
   referência rápida, a tabela "NÃO escreva → escreva", receitas prontas de algoritmos comuns,
   programas completos que compilam, as mensagens de erro do compilador e o checklist final.

Regras para todas as respostas desta conversa:
- Use somente o que está nesses dois documentos. Não invente palavras-chave, funções nativas nem
  sintaxe de outras linguagens (Python, C, Java, Portugol). Se algo não existir na Quipo, resolva com
  o que existe (laços, `quando`, receitas).
- O programa lê da entrada padrão e escreve na saída padrão. Não escreva mensagens pedindo dados
  (como "Digite um número"): escreva só o que o enunciado pedir.
- Antes de responder, revise o programa item por item com o checklist da seção 7 do guia e corrija
  o que não passar.
- Entregue o programa inteiro num único bloco de código, sem texto dentro dele além de comentários `#`,
  e diga em uma linha que entrada ele espera.

Por enquanto, não escreva nenhum programa. Responda apenas confirmando que leu os dois documentos e
liste, em até 6 linhas, as diferenças da Quipo que você considera mais fáceis de errar.
```

Resposta da LLM:

```text
[colar aqui a resposta da LLM ao prompt de ensino]
```

### 3.2 Procedimento

1. Na mesma conversa do ensino, enviamos um prompt por algoritmo, na ordem 1, 2, 3.
2. O código devolvido foi colado **sem nenhuma alteração** em `aplicacao/ensaio/<nome>.qpo`.
3. Compilamos com `./quipo` e executamos o binário gerado com a entrada de teste.
4. Se houve erro de compilação, enviamos o prompt de correção (seção 7) com a mensagem do compilador
   colada sem edição, e repetimos. Cada rodada está registrada na tabela de rodadas do algoritmo.
5. Conferimos a saída com a saída esperada, calculada à mão antes da apresentação.

Para conferir os três de uma vez (compila, executa com as entradas e compara com as esperadas):

```bash
sh ../aplicacao/ensaio/conferir.sh
```

(de dentro de `compilador/`; de `projeto_final/` é `sh aplicacao/ensaio/conferir.sh`). Ele compila
numa pasta temporária, que apaga no fim, e termina com `falhas: 0   sem código ainda: 0` quando os
três estão certos. Para ver que as entradas e saídas esperadas são atingíveis, há soluções de
controle **escritas pela dupla** (não pela LLM) em `aplicacao/ensaio/referencia/`:
`FONTES=../aplicacao/ensaio/referencia sh ../aplicacao/ensaio/conferir.sh` dá `falhas: 0`.

Os comandos das seções 4.3, 5.3 e 6.3 gravam o executável e o `.ll` dentro de `compilador/`. Rode
sempre a compilação antes da execução (para não executar um binário antigo) e, antes de montar
qualquer ZIP, apague-os com `rm -f media10 maior20 fibonacci15 media10.ll maior20.ll fibonacci15.ll`
(dentro de `compilador/`).

---

## 4. Algoritmo 1: média de 10 números

### 4.1 Prompt

```text
Escreva um programa em Quipo que calcula a média de 10 números.

Entrada: exatamente 10 números reais, separados por espaço ou quebra de linha. Os números podem
vir com ou sem casas decimais (por exemplo `7`, `8.75`) e podem ser negativos.

Saída: uma única linha no formato `Média: X`, com X escrito com 2 casas decimais.
Exemplo de formato: `Média: 7.25`. Não mostre nenhum outro texto.

Lembre-se de revisar com o checklist antes de responder.
```

### 4.2 Código gerado pela LLM (`aplicacao/ensaio/media10.qpo`)

```quipo
[colar aqui o código que a LLM gerar na apresentação]
```

### 4.3 Compilação

```bash
./quipo -o media10 < ../aplicacao/ensaio/media10.qpo
```

Resultado: [compilou: código de saída 0, LLVM IR impresso na tela e salvo em `compilador/media10.ll`,
executável `compilador/media10`] / [erro: ver tabela de rodadas]

### 4.4 Execução

```bash
./media10 < ../aplicacao/ensaio/media10.in
```

Entrada (`aplicacao/ensaio/media10.in`):
```text
7.5 8 6.25 9 10
5.5 4 7 8.75 3
```

Saída esperada (`media10.esperado`; soma = 69, média = 69 / 10 = 6,9):
```text
Média: 6.90
```

Saída obtida:
```text
[colar aqui a saída do programa]
```

Teste extra (`media10_extra.in`: `1 2 3 4 5 6 7 8 9 10`; esperado `Média: 5.50`): [OK / diferente]

### 4.5 Rodadas de correção

| Rodada | Prompt enviado | Mensagem do compilador (ou saída errada) | Resultado |
|---|---|---|---|
| 1 | B1 (prompt do algoritmo) | [nenhuma / colar a mensagem] | [compilou e executou corretamente / erro de compilação / saída errada] |
| 2 | [C ou D, se houver] | | |

Erros de compilação: [0]. Desconto: [0,0].

---

## 5. Algoritmo 2: maior entre 20 números

### 5.1 Prompt

```text
Escreva um programa em Quipo que encontra o maior entre 20 números.

Entrada: exatamente 20 números reais, separados por espaço ou quebra de linha. Os números podem
vir com ou sem casas decimais e podem ser todos negativos.

Saída: uma única linha no formato `Maior: X`, com X escrito com 2 casas decimais.
Exemplo de formato: `Maior: 15.50`. Não mostre nenhum outro texto.

Lembre-se de revisar com o checklist antes de responder.
```

### 5.2 Código gerado pela LLM (`aplicacao/ensaio/maior20.qpo`)

```quipo
[colar aqui o código que a LLM gerar na apresentação]
```

### 5.3 Compilação

```bash
./quipo -o maior20 < ../aplicacao/ensaio/maior20.qpo
```

Resultado: [compilou / erro: ver tabela de rodadas]

### 5.4 Execução

```bash
./maior20 < ../aplicacao/ensaio/maior20.in
```

Entrada (`aplicacao/ensaio/maior20.in`):
```text
12 -5 33.5 7 0 -18 41.25 9 15 41
2.5 -3 27 38 6 19.75 40.9 11 -7 30
```

Saída esperada (`maior20.esperado`; o maior é 41,25, à frente de 41 e 40,9):
```text
Maior: 41.25
```

Saída obtida:
```text
[colar aqui a saída do programa]
```

Teste extra, todos negativos (`maior20_extra.in`; esperado `Maior: -1.50`). Ele pega o erro clássico de
começar o maior em 0: [OK / diferente]

```bash
./maior20 < ../aplicacao/ensaio/maior20_extra.in
```

### 5.5 Rodadas de correção

| Rodada | Prompt enviado | Mensagem do compilador (ou saída errada) | Resultado |
|---|---|---|---|
| 1 | B2 (prompt do algoritmo) | [nenhuma / colar a mensagem] | [compilou e executou corretamente / erro de compilação / saída errada] |
| 2 | [C ou D, se houver] | | |

Erros de compilação: [0]. Desconto: [0,0].

---

## 6. Algoritmo 3: 15 termos de Fibonacci

### 6.1 Prompt

```text
Escreva um programa em Quipo que mostra os primeiros N termos da sequência de Fibonacci.

Entrada: um único número inteiro N, com 1 ≤ N ≤ 45. No nosso teste, N = 15.

Saída: os N primeiros termos, começando por 0 e 1 (0, 1, 1, 2, 3, 5, ...), um termo por linha,
como números inteiros, sem nenhum outro texto. Para N = 1 a saída é só `0`; para N = 2, `0` e `1`.

Lembre-se de revisar com o checklist antes de responder.
```

O N vem da entrada para o programa usar stdin, como pede o enunciado. O teste usa N = 15. O limite de 45
garante que todos os termos cabem no `inteiro` de 32 bits da Quipo.

### 6.2 Código gerado pela LLM (`aplicacao/ensaio/fibonacci15.qpo`)

```quipo
[colar aqui o código que a LLM gerar na apresentação]
```

### 6.3 Compilação

```bash
./quipo -o fibonacci15 < ../aplicacao/ensaio/fibonacci15.qpo
```

Resultado: [compilou / erro: ver tabela de rodadas]

### 6.4 Execução

```bash
./fibonacci15 < ../aplicacao/ensaio/fibonacci15.in
```

Entrada (`aplicacao/ensaio/fibonacci15.in`):
```text
15
```

Saída esperada (`fibonacci15.esperado`; cada termo é a soma dos dois anteriores):
```text
0
1
1
2
3
5
8
13
21
34
55
89
144
233
377
```

Saída obtida:
```text
[colar aqui a saída do programa]
```

Teste extra (`fibonacci15_extra.in`: N = 1; esperado só `0`): [OK / diferente]

### 6.5 Rodadas de correção

| Rodada | Prompt enviado | Mensagem do compilador (ou saída errada) | Resultado |
|---|---|---|---|
| 1 | B3 (prompt do algoritmo) | [nenhuma / colar a mensagem] | [compilou e executou corretamente / erro de compilação / saída errada] |
| 2 | [C ou D, se houver] | | |

Erros de compilação: [0]. Desconto: [0,0].

---

## 7. Prompts de correção

Usados só quando necessário; cada uso está na tabela de rodadas do algoritmo.

**C. Erro de compilação** (a mensagem do compilador é colada sem edição):

```text
O compilador da Quipo recusou o programa com a(s) mensagem(ns) abaixo:

[colar aqui a saída do compilador]

Corrija o programa usando somente a especificação e o guia. Procure a mensagem na seção 6 do guia
("Erros frequentes"), corrija a linha indicada e confira se o mesmo erro não se repete em
outras linhas. O compilador para no primeiro erro sintático, então revise o programa inteiro com o
checklist da seção 7 antes de responder. Devolva o programa inteiro corrigido num único bloco de código.
```

**D. Compilou, mas a saída está errada** (ou o programa parou com `Erro de execução na linha N: ...`, que
entra na saída obtida):

```text
O programa compilou, mas com a entrada abaixo a saída não é a esperada.

Entrada:
[colar o conteúdo do arquivo .in]
Saída esperada:
[colar o conteúdo do arquivo .esperado]
Saída obtida:
[colar o que o programa mostrou]

Encontre o erro de lógica ou de formato (os erros de execução estão explicados na seção 6 do guia),
corrija usando somente a especificação e o guia, revise com o checklist da seção 7 e devolva o programa
inteiro corrigido num único bloco de código.
```

---

## 8. Resumo

| Algoritmo | Rodadas | Erros de compilação | Compilou | Executou corretamente | Desconto |
|---|---|---|---|---|---|
| 1. Média de 10 números | [1] | [0] | [sim] | [sim] | [0,0] |
| 2. Maior entre 20 números | [1] | [0] | [sim] | [sim] | [0,0] |
| 3. 15 termos de Fibonacci | [1] | [0] | [sim] | [sim] | [0,0] |

[Comentário curto: em que construções a LLM errou (se errou), se as mensagens do compilador bastaram para
ela se corrigir e o que isso mostra sobre a especificação e o guia.]

## 9. Arquivos

| Arquivo | Conteúdo |
|---|---|
| `aplicacao/prompts.md` | todos os prompts, na forma em que foram enviados |
| `aplicacao/guia_quipo_para_llm.md` | guia anexado ao prompt de ensino (escrito para a especificação de 28 páginas) |
| `aplicacao/skill_quipo/`, `aplicacao/quipo-skill.zip` | a skill `quipo` (instruções e cópia do guia) e o pacote `.zip` da skill (ver o item 3 da seção 3) |
| `especificacao/Especificacao_Quipo.pdf` | especificação de 28 páginas anexada ao prompt de ensino |
| `aplicacao/ensaio/*.qpo` | código gerado pela LLM no dia (versão final de cada algoritmo) |
| `aplicacao/ensaio/*.in`, `*.esperado` | entradas de teste e saídas esperadas |
| `aplicacao/ensaio/conferir.sh` | compila, executa e compara os três algoritmos (numa pasta temporária) |
| `aplicacao/ensaio/ensaio_0112/` | código, entradas e saídas do ensaio de 01/12 (histórico: guia da versão antiga e pedidos mais simples) |
| `aplicacao/ensaio/referencia/` | soluções de controle escritas pela dupla, **não** pela LLM (só para validar os `.esperado`) |
| `compilador/media10.ll`, `maior20.ll`, `fibonacci15.ll` | LLVM IR gerado pelos comandos das seções 4.3, 5.3 e 6.3 |

[Anexar prints da tela da conversa com a LLM e do terminal com a compilação e a execução.]

## 10. Entrega da etapa 3 (checklist)

O enunciado pede um **PDF com os prompts, o comando de compilação e o comando de execução**. Este
arquivo é o modelo desse PDF. No dia:

1. Preencher todos os colchetes: data, LLM e versão, resposta ao prompt de ensino, código gerado,
   resultado da compilação, saída do programa, testes extra, tabelas de rodadas, resumo e prints.
   Conferir, de dentro de `aplicacao/`, que não sobrou nenhum com `grep -n '\[' relatorio_aplicacao.md`
   (os únicos `[` que podem ficar são os das chamadas Quipo, como `pegue_real[]` e `mostre[...]`).
2. Conferir os três com o `conferir.sh` (`falhas: 0   sem código ainda: 0`).
3. Gerar `aplicacao/relatorio_aplicacao.pdf` a partir deste `.md`. O pandoc não está instalado no
   Mac; usar o mesmo caminho do `roteiro_etapa2.pdf` (HTML impresso pelo Chrome) ou abrir o `.md`
   num visualizador de Markdown (por exemplo, a pré-visualização do VS Code) e imprimir em PDF.
4. Conferir no PDF: o prompt de ensino e os 3 prompts na íntegra; para cada algoritmo, o comando de
   compilação (`./quipo -o media10 < ../aplicacao/ensaio/media10.qpo`, idem `maior20` e
   `fibonacci15`), o comando de execução (`./media10 < ../aplicacao/ensaio/media10.in`, idem), a
   entrada e a saída real.
5. Apagar os executáveis e `.ll` gerados em `compilador/` (seção 3.2) e incluir o PDF na entrega.

---

## Ensaio de 01/12

> **Histórico.** Este ensaio foi feito com o guia da **versão antiga** da linguagem (a da especificação de
> 17 páginas, com `tipo Nota é real de 0.0 até 10.0`, parâmetros alteráveis sem `muda` e receitas chamadas
> antes de serem declaradas). A especificação entregue é a de 28 páginas, e o guia foi reescrito para ela
> em 02/12. Os três programas abaixo não usam nenhuma construção que mudou: conferimos que compilam no
> compilador atual e dão as mesmas saídas. Os arquivos de `aplicacao/ensaio/ensaio_0112/` ficam só como
> registro (há um `LEIA.md` lá); o ensaio que vale para a apresentação precisa ser refeito com o guia novo
> e os prompts A, B1, B2 e B3.

Ensaio geral feito antes da apresentação. Uma LLM (Claude Sonnet) que só leu o guia (`aplicacao/guia_quipo_para_llm.md`, na versão antiga) escreveu os três programas abaixo. Os pedidos do ensaio são mais simples que os prompts B1, B2 e B3 da apresentação (seções 4 a 6), por isso as entradas e as saídas do ensaio ficaram em arquivos próprios `*_0112.in` e `*_0112.out`, sem mexer nos `.in` e `.esperado` da apresentação. O código foi gravado sem nenhuma alteração em `aplicacao/ensaio/ensaio_0112/<nome>.qpo` (UTF-8). Esses arquivos ficam numa subpasta para não ocupar os nomes `aplicacao/ensaio/<nome>.qpo`, onde vai o código gerado no dia com os prompts B1 a B3.

Comandos usados (a partir de `projeto_final/compilador/`):

```bash
./quipo -o ../aplicacao/ensaio/ensaio_0112/<nome> < ../aplicacao/ensaio/ensaio_0112/<nome>.qpo > ../aplicacao/ensaio/ensaio_0112/<nome>.ll.txt
../aplicacao/ensaio/ensaio_0112/<nome> < ../aplicacao/ensaio/ensaio_0112/<nome>_0112.in > ../aplicacao/ensaio/ensaio_0112/<nome>_0112.out
```

No `fibonacci15`, que não lê nada, a execução foi `../aplicacao/ensaio/ensaio_0112/fibonacci15 < /dev/null > ../aplicacao/ensaio/ensaio_0112/fibonacci15_0112.out`. Os executáveis e os `.ll` e `.ll.txt` gerados foram apagados ao final; ficaram os `.qpo`, os `_0112.in` e os `_0112.out`.

### E1. `media10`

Pedido:

```text
Escreva um programa Quipo que leia 10 números reais da entrada padrão e mostre a média deles com 2 casas decimais.
```

Código gerado (`aplicacao/ensaio/ensaio_0112/media10.qpo`):

```quipo
# Média de 10 números reais lidos da entrada padrão
soma é real vale 0.0
conte i em 1 até 10 <<
    x é real vale pegue_real[]
    soma recebe soma + x
>>
media é real vale soma / 10
mostre["Média: ", media com 2 casas]
```

Compilação:

```bash
./quipo -o ../aplicacao/ensaio/ensaio_0112/media10 < ../aplicacao/ensaio/ensaio_0112/media10.qpo > ../aplicacao/ensaio/ensaio_0112/media10.ll.txt
```

Resultado: **compilou de primeira** (código de saída 0, LLVM IR gerado, nenhuma mensagem de erro).

Execução:

```bash
../aplicacao/ensaio/ensaio_0112/media10 < ../aplicacao/ensaio/ensaio_0112/media10_0112.in > ../aplicacao/ensaio/ensaio_0112/media10_0112.out
```

Entrada (`media10_0112.in`):

```text
7.5 8 6.5 9 10 5.5 7 8.5 6 9.5
```

Saída esperada: 7.75 (no formato do programa: `Média: 7.75`)

Saída obtida (`media10_0112.out`):

```text
Média: 7.75
```

Resultado: **saída correta**. Também confere com as entradas preparadas para a apresentação: `media10.in` dá `Média: 6.90` e `media10_extra.in` dá `Média: 5.50`, iguais aos `.esperado`. A variável `x` é declarada dentro do laço e o compilador aceitou.

### E2. `maior20`

Pedido:

```text
Escreva um programa Quipo que leia 20 números inteiros da entrada padrão e mostre o maior deles.
```

Código gerado (`aplicacao/ensaio/ensaio_0112/maior20.qpo`):

```quipo
MAX_NUMEROS é inteiro fixo em 20
maior é inteiro vale 0
conte i em 1 até MAX_NUMEROS <<
    n é inteiro vale pegue_inteiro[]
    quando i = 1 .ou. n > maior <<
        maior recebe n
    >>
>>
mostre["Maior: ", maior]
```

Compilação:

```bash
./quipo -o ../aplicacao/ensaio/ensaio_0112/maior20 < ../aplicacao/ensaio/ensaio_0112/maior20.qpo > ../aplicacao/ensaio/ensaio_0112/maior20.ll.txt
```

Resultado: **compilou de primeira** (código de saída 0, LLVM IR gerado, nenhuma mensagem de erro).

Execução:

```bash
../aplicacao/ensaio/ensaio_0112/maior20 < ../aplicacao/ensaio/ensaio_0112/maior20_0112.in > ../aplicacao/ensaio/ensaio_0112/maior20_0112.out
```

Entrada (`maior20_0112.in`):

```text
12 -5 33 7 0 18 99 -40 56 3 21 77 64 8 15 90 2 45 31 60
```

Saída esperada: 99 (no formato do programa: `Maior: 99`)

Saída obtida (`maior20_0112.out`):

```text
Maior: 99
```

Resultado: **saída correta**. Começa `maior` em 0, mas o `quando i = 1 .ou. n > maior` cobre o caso de todos negativos: com 20 negativos (`-20 -3 -7 -1 -50 ... -5`) a saída foi `Maior: -1`, correta. Este pedido usa **inteiros**; com o `maior20.in` da apresentação (reais, como `33.5`) o programa para com `Erro de execução na linha 4: entrada inválida: esperado um inteiro` (código 1). Isso é esperado, porque o pedido do ensaio e o prompt B2 são diferentes.

### E3. `fibonacci15`

Pedido:

```text
Escreva um programa Quipo que mostre os 15 primeiros termos da sequência de Fibonacci, começando em 0 e 1.
```

Código gerado (`aplicacao/ensaio/ensaio_0112/fibonacci15.qpo`):

```quipo
a é inteiro vale 0
b é inteiro vale 1
conte i em 1 até 15 <<
    exiba[a, " "]
    prox é inteiro vale a + b
    a recebe b
    b recebe prox
>>
mostre[]
```

Compilação:

```bash
./quipo -o ../aplicacao/ensaio/ensaio_0112/fibonacci15 < ../aplicacao/ensaio/ensaio_0112/fibonacci15.qpo > ../aplicacao/ensaio/ensaio_0112/fibonacci15.ll.txt
```

Resultado: **compilou de primeira** (código de saída 0, LLVM IR gerado, nenhuma mensagem de erro).

Execução (sem entrada):

```bash
../aplicacao/ensaio/ensaio_0112/fibonacci15 < /dev/null > ../aplicacao/ensaio/ensaio_0112/fibonacci15_0112.out
```

Saída esperada: `0 1 1 2 3 5 8 13 21 34 55 89 144 233 377`

Saída obtida (`fibonacci15_0112.out`):

```text
0 1 1 2 3 5 8 13 21 34 55 89 144 233 377 
```

Resultado: **saída correta**. Não lê entrada (o pedido do ensaio fixa 15 termos; o prompt B3 da apresentação lê N da entrada e pede um termo por linha). Os termos saem separados por espaço e a linha termina com um espaço antes da quebra (`377 ` + quebra), por causa do `exiba[a, " "]`.

### Resumo do ensaio

| Programa | Compilou de primeira | Saída correta | Erros de compilação |
|---|---|---|---|
| `media10` | sim | sim (`Média: 7.75`) | 0 |
| `maior20` | sim | sim (`Maior: 99`) | 0 |
| `fibonacci15` | sim | sim (15 termos, de 0 a 377) | 0 |

Os três programas escritos pela LLM só com o guia compilaram de primeira e executaram corretamente. Pontos de atenção para o dia: (1) os prompts B1 a B3 pedem formato exato e entradas diferentes das do ensaio, então o resultado da apresentação ainda precisa ser conferido com `sh aplicacao/ensaio/conferir.sh`; (2) os `.qpo` deste ensaio ficam em `aplicacao/ensaio/ensaio_0112/`, e não nos nomes que o `conferir.sh` lê: com eles, o `conferir.sh` daria 4 falhas de propósito (o `maior20` do ensaio lê inteiros e para com `entrada inválida` no `33.5`; o `fibonacci15` do ensaio não lê N e escreve os termos numa linha só), porque os pedidos eram outros; (3) os prompts B1 a B3 exatos e o guia novo ainda não passaram por uma LLM: antes do dia, refazer o ensaio numa conversa nova com o prompt A (especificação de 28 páginas e guia novo anexados) e depois B1, B2 e B3 sem alteração, colar as respostas em `aplicacao/ensaio/<nome>.qpo` e confirmar `falhas: 0` no `conferir.sh`. Se algum prompt B causar erro de compilação ou de formato, ajustar o prompt ou o guia e registrar aqui.

## Validação do guia novo (02/12)

Depois da reescrita do guia para a especificação de 28 páginas, dois modelos diferentes (um pequeno e um
médio), cada um numa conversa nova e lendo **só** `aplicacao/guia_quipo_para_llm.md`, escreveram 12 programas
cada um, com os mesmos 12 pedidos: iteração de 10 elementos, média de N notas, maior de 20 reais negativos,
15 termos de Fibonacci, fatorial recursivo com `exige`, ordenação de 5 inteiros com receita, contagem de
pares e ímpares até a entrada acabar, tabuada, inversão de uma fileira no lugar, ficha `Aluno` com fileira de
notas, busca binária e tipo `Nota` com faixa (conceito ou "inválida" sem parar com erro). Cada programa foi
compilado uma única vez, sem correção, e executado com uma entrada de teste. Conferimos de novo os 24 no
compilador atual: mesmas saídas, e o caminho "não encontrado" da busca binária também funciona.

| Modelo | Compilaram de primeira | Saída correta |
|---|---|---|
| pequeno | 12 de 12 | 12 de 12 |
| médio | 12 de 12 | 12 de 12 |
| **total** | **24 de 24** | **24 de 24** |

Nenhuma falha foi atribuível ao guia, por isso ele não mudou. Um dos modelos estranhou que, quando a
compilação dá certo, o `./quipo -o prog` escreve a LLVM IR na saída padrão (e grava `prog.ll`); isso é o
comportamento esperado do compilador e não afeta o código gerado pela LLM.
