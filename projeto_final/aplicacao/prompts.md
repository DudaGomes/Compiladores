# Prompts da etapa 3 (aplicação)

Roteiro de uso, sempre numa **conversa nova** com a LLM:

1. Enviar o **prompt de ensino** (seção A) com dois anexos:
   - `especificacao/Especificacao_Quipo.pdf` (a especificação de 28 páginas entregue em 30/11);
   - `aplicacao/guia_quipo_para_llm.md` (o guia resumido, escrito para essa mesma especificação, com as
     mensagens de erro na seção 6 e o checklist na seção 7).
2. Na mesma conversa, enviar **um prompt de algoritmo por vez** (seção B), na ordem 1, 2, 3.
3. Colar o código que a LLM devolver em `aplicacao/ensaio/<nome>.qpo`, compilar e executar (comandos no
   `relatorio_aplicacao.md`, a partir de `projeto_final/compilador/`, ou tudo de uma vez com
   `sh aplicacao/ensaio/conferir.sh` a partir de `projeto_final/`; o certo é terminar com
   `falhas: 0   sem código ainda: 0`). O código do ensaio de 01/12 fica em
   `aplicacao/ensaio/ensaio_0112/` (histórico: feito com o guia da versão antiga da linguagem) e as
   soluções de controle da dupla (que **não** são da LLM) em `aplicacao/ensaio/referencia/`; nenhum dos
   dois ocupa os nomes que o `conferir.sh` lê.
4. Se o compilador acusar erro, enviar o **prompt de correção** (seção C) com a mensagem do compilador
   colada sem edição. Se compilar mas a saída sair errada, usar o prompt da seção D.
5. Anotar cada rodada (prompt enviado, mensagem do compilador, resultado) na tabela do relatório.

Antes do dia, ensaiar este roteiro inteiro uma vez, numa conversa nova, com os prompts A, B1, B2 e B3
**exatamente** como estão aqui: o ensaio de 01/12 usou pedidos mais simples e o guia da versão antiga da
linguagem (especificação de 17 páginas), então nem os prompts B nem o guia novo foram testados numa LLM.

Regras que seguimos para o ensaio ser honesto:
- Só entra no `.qpo` o código que a LLM escreveu. Nós **não** corrigimos nada à mão.
- A mensagem do compilador vai colada **exatamente** como saiu, sem dica a mais.
- Os prompts são copiados daqui sem mudança; se precisar mudar algum, anotar no relatório.

---

## A. Prompt de ensino

> Vou te ensinar a **Quipo**, uma linguagem de programação que nós criamos para a disciplina de
> Compiladores. Ela não existe fora deste trabalho, então você não a conhece de antes.
>
> Em anexo estão:
> 1. **Especificacao_Quipo.pdf**: a especificação oficial da linguagem (léxico, sintaxe, tipos e
>    semântica). Ela é a fonte da verdade.
> 2. **guia_quipo_para_llm.md**: um guia resumido com as regras de ouro, um gabarito de programa, a
>    referência rápida, a tabela "NÃO escreva → escreva", receitas prontas de algoritmos comuns,
>    programas completos que compilam, as mensagens de erro do compilador e o checklist final.
>
> Regras para todas as respostas desta conversa:
> - Use **somente** o que está nesses dois documentos. Não invente palavras-chave, funções nativas nem
>   sintaxe de outras linguagens (Python, C, Java, Portugol). Se algo não existir na Quipo, resolva com
>   o que existe (laços, `quando`, receitas).
> - O programa lê da entrada padrão e escreve na saída padrão. Não escreva mensagens pedindo dados
>   (como "Digite um número"): escreva só o que o enunciado pedir.
> - Antes de responder, revise o programa item por item com o **checklist da seção 7 do guia** e corrija
>   o que não passar.
> - Entregue o programa inteiro num único bloco de código, sem texto dentro dele além de comentários `#`,
>   e diga em uma linha que entrada ele espera.
>
> Por enquanto, não escreva nenhum programa. Responda apenas confirmando que leu os dois documentos e
> liste, em até 6 linhas, as diferenças da Quipo que você considera mais fáceis de errar.

(A resposta da LLM a este prompt entra no relatório como evidência de que o ensino foi feito.)

---

## B. Prompts dos algoritmos

### B1. Média de 10 números (`media10`)

> Escreva um programa em Quipo que calcula a **média de 10 números**.
>
> **Entrada**: exatamente 10 números reais, separados por espaço ou quebra de linha. Os números podem
> vir com ou sem casas decimais (por exemplo `7`, `8.75`) e podem ser negativos.
>
> **Saída**: uma única linha no formato `Média: X`, com X escrito com 2 casas decimais.
> Exemplo de formato: `Média: 7.25`. Não mostre nenhum outro texto.
>
> Lembre-se de revisar com o checklist antes de responder.

### B2. Maior entre 20 números (`maior20`)

> Escreva um programa em Quipo que encontra o **maior entre 20 números**.
>
> **Entrada**: exatamente 20 números reais, separados por espaço ou quebra de linha. Os números podem
> vir com ou sem casas decimais e **podem ser todos negativos**.
>
> **Saída**: uma única linha no formato `Maior: X`, com X escrito com 2 casas decimais.
> Exemplo de formato: `Maior: 15.50`. Não mostre nenhum outro texto.
>
> Lembre-se de revisar com o checklist antes de responder.

### B3. 15 termos de Fibonacci (`fibonacci15`)

> Escreva um programa em Quipo que mostra os **primeiros N termos da sequência de Fibonacci**.
>
> **Entrada**: um único número inteiro N, com 1 ≤ N ≤ 45. No nosso teste, N = 15.
>
> **Saída**: os N primeiros termos, começando por 0 e 1 (0, 1, 1, 2, 3, 5, ...), **um termo por linha**,
> como números inteiros, sem nenhum outro texto. Para N = 1 a saída é só `0`; para N = 2, `0` e `1`.
>
> Lembre-se de revisar com o checklist antes de responder.

---

## C. Prompt de correção (erro de compilação)

Usar quando `./quipo` terminar com código 1. Colar **todas** as linhas que o compilador escreveu, sem editar.

> O compilador da Quipo recusou o programa com a(s) mensagem(ns) abaixo:
>
> ```text
> [colar aqui a saída do compilador, por exemplo:
> Erro sintático na linha 4: '=' só compara; a atribuição é feita com recebe (x recebe 5)]
> ```
>
> Corrija o programa usando **somente** a especificação e o guia. Procure a mensagem na **seção 6 do guia**
> ("Erros frequentes"), corrija a linha indicada e confira se o mesmo erro não se repete em
> outras linhas. O compilador para no primeiro erro sintático, então revise o programa inteiro com o
> **checklist da seção 7** antes de responder. Devolva o programa **inteiro** corrigido num único bloco
> de código.

---

## D. Prompt de correção (compilou, mas a saída está errada)

Usar quando o programa compilar e a saída não bater com a esperada, ou quando ele parar com
`Erro de execução na linha N: ...` (não custa ponto de compilação, mas o algoritmo só pontua se executar
corretamente). Se houver erro de execução, ele entra na "Saída obtida".

> O programa compilou, mas com a entrada abaixo a saída não é a esperada.
>
> Entrada:
> ```text
> [colar o conteúdo do arquivo .in]
> ```
> Saída esperada:
> ```text
> [colar o conteúdo do arquivo .esperado]
> ```
> Saída obtida:
> ```text
> [colar o que o programa mostrou]
> ```
>
> Encontre o erro de lógica ou de formato (os erros de execução estão explicados na seção 6 do guia),
> corrija usando somente a especificação e o guia, revise com o checklist da seção 7 e devolva o programa
> **inteiro** corrigido num único bloco de código.
