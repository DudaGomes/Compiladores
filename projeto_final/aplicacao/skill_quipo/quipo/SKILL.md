---
name: quipo
description: Escreve, explica e corrige programas na linguagem Quipo (linguagem em português do projeto de Compiladores da UFPI, arquivos .qpo, com recebe, quando/contrario, conforme/sendo, durante, conte ... em ... até, basta, receita ... usa/muda/dá/exige, fileira, ficha, tipo com faixa, mostre[...], pegue_inteiro[]). Use sempre que pedirem código, exemplo, laço, iteração, função, exercício ou explicação "na linguagem quipo", "em Quipo" ou sobre um arquivo .qpo, mesmo que o pedido seja curto como "faça uma iteração de 10 elementos em quipo".
---

# Quipo

A Quipo não é uma linguagem conhecida: **nunca escreva de memória nem "parecido com Python"**.
A referência é a especificação de 28 páginas (`projeto_final/especificacao/Especificacao_Quipo.pdf`); o guia
abaixo a resume e foi conferido com o compilador.

## Como trabalhar

1. **Leia `references/guia.md` inteiro antes de escrever qualquer código Quipo.** Ele é o guia
   validado com o compilador real: regras de ouro, gabarito de programa, referência, tabela
   "NÃO escreva → escreva", receitas prontas, programas completos, mensagens de erro e o checklist final.
2. Escreva o programa seguindo o guia. Em pedidos vagos (ex.: "uma iteração de 10 elementos"),
   escolha a solução mais simples e típica: constante `N é inteiro fixo em 10`, `fileira 1 até N`,
   `conte`, `mostre` (há um modelo pronto na seção 4 do guia).
3. Se você tiver acesso ao terminal e ao compilador (pasta `projeto_final/compilador/` do projeto, com o
   executável `quipo`), **compile e rode antes de responder**:
   ```bash
   cd "/Volumes/HD duda/analisador/projeto_final/compilador"
   ./quipo -o /tmp/quipo_prog < programa.qpo > /dev/null && /tmp/quipo_prog < entrada.txt
   ```
   Se der `Erro léxico|sintático|semântico na linha N: ...`, corrija com a seção 6 do guia e
   compile de novo. Se o programa parar com `Erro de execução na linha N: ...`, a seção 6 também
   explica a causa.
4. Revise com o checklist da seção 7 do guia.
5. Responda com **um único bloco de código** e uma linha dizendo que entrada o programa espera
   (e, se útil, a saída para um exemplo de entrada).

## Lembrete rápido (o guia tem o resto)

- Uma sentença por linha; blocos `<< >>` com o `<<` na linha do cabeçalho; comentário com `#`.
- `x é inteiro vale 0` declara (uma variável por linha); `x recebe x + 1` atribui; `=` compara, `~=` é diferente.
- Tudo é declarado antes do uso, **inclusive as receitas**: elas vão no começo do arquivo.
- Maiúsculas e acentos não contam nos nomes: `N` e `n` são o mesmo nome.
- Chamadas com colchetes: `mostre["Total: ", t]`, `pegue_real[]`, `f[a, b]`.
- `v@i`, `v@(i + 1)` (posição); `p:campo` (campo); `fileira 1 até 10 de real`; `ficha Nome << ... >>`;
  `tipo Nota é real 0.0 até 10.0` (sem `de`); constante `MAX é inteiro fixo em 100`; fatia `v@(1 até n)`.
- `quando c << >> contrario quando d << >> contrario << >>`; `conforme x << sendo 1 até 5 << >> contrario << >> >>`;
  `durante c << >>`; `conte i em 1 até 10 << >>` (`pulando -1` para descer); `basta` / `basta quando c`.
- `.e.`, `.ou.`, `.não.`; `verdade`/`mentira`; `/` dá real; `quociente` e `resto` para inteiros.
- `receita f usa a é inteiro, muda v é fileira de real dá real exige a > 0 << devolva ... >>`:
  parâmetro sem `muda` é só leitura; `fileira de T` sem faixa aceita qualquer faixa.
- `mostre` cola os valores sem espaço e pula linha; `exiba` não pula linha; real sai com 2 casas (`com N casas`).
- Ler depois do fim da entrada para o programa: use `durante .não. acabou[] <<` para ler até acabar.
