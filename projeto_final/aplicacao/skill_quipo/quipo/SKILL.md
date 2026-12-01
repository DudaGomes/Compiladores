---
name: quipo
description: Escreve, explica e corrige programas na linguagem Quipo (linguagem em português do projeto de Compiladores da UFPI, arquivos .qpo, com recebe, quando/contrario, durante, conte ... em ... até, receita, fileira, ficha, mostre[...], pegue_inteiro[]). Use sempre que pedirem código, exemplo, laço, iteração, função, exercício ou explicação "na linguagem quipo", "em Quipo" ou sobre um arquivo .qpo, mesmo que o pedido seja curto como "faça uma iteração de 10 elementos em quipo".
---

# Quipo

A Quipo não é uma linguagem conhecida: **nunca escreva de memória nem "parecido com Python"**.

## Como trabalhar

1. **Leia `references/guia.md` inteiro antes de escrever qualquer código Quipo.** Ele é o guia
   validado com o compilador real: regras, referência, tabela "NÃO escreva → escreva", padrões,
   programas completos, mensagens de erro e o checklist final.
2. Escreva o programa seguindo o guia. Em pedidos vagos (ex.: "uma iteração de 10 elementos"),
   escolha a solução mais simples e típica: fileira `1 até 10`, `conte`, `mostre`.
3. Se você tiver acesso ao terminal e ao compilador (pasta `compilador/` do projeto, com o
   executável `quipo`), **compile e rode antes de responder**:
   ```bash
   cd "/Volumes/HD duda/analisador/projeto_final/compilador"
   ./quipo -o /tmp/prog < programa.qpo > /dev/null && /tmp/prog < entrada.txt
   ```
   Se der `Erro léxico|sintático|semântico na linha N: ...`, corrija com a seção 6 do guia e
   compile de novo.
4. Revise com o checklist da seção 7 do guia.
5. Responda com **um único bloco de código** e uma linha dizendo que entrada o programa espera
   (e, se útil, a saída para um exemplo de entrada).

## Lembrete rápido (o guia tem o resto)

- Uma sentença por linha; blocos `<< >>` com o `<<` na linha do cabeçalho; comentário com `#`.
- `x é inteiro vale 0` declara (uma variável por linha); `x recebe x + 1` atribui; `=` compara, `~=` é diferente.
- Chamadas com colchetes: `mostre["Total: ", t]`, `pegue_real[]`, `f[a, b]`.
- `v@i` (posição), `p:campo` (campo); `fileira 1 até 10 de real`; `ficha Nome << ... >>`.
- `quando c << >> contrario quando d << >> contrario << >>`; `durante c << >>`;
  `conte i em 1 até 10 << >>` (`pulando -1` para descer); `basta`.
- `.e.`, `.ou.`, `.nao.`; `verdade`/`mentira`; `/` dá real; `quociente` e `resto` para inteiros.
- `receita f usa a é inteiro, v é fileira 1 até 10 de real dá real << devolva ... >>`.
- `mostre` cola os valores sem espaço e pula linha; `exiba` não pula linha; real sai com 2 casas.
