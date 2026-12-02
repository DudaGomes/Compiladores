# Soluções de controle (escritas pela dupla, NÃO pela LLM)

Estes três programas foram escritos por nós para provar que as entradas (`../*.in`) e as saídas
esperadas (`../*.esperado`) dos prompts B1, B2 e B3 estão corretas e podem ser atingidas com a Quipo.
Eles usam a sintaxe da especificação entregue (`especificacao/Especificacao_Quipo.pdf`, 28 páginas):
constante `fixo em`, redução `media_de`, receita declarada antes da chamada, com `exige`.
**Não são código gerado pela LLM** e não entram na nota da etapa 3: o código da LLM vai em
`aplicacao/ensaio/<nome>.qpo`, colado sem alteração no dia da apresentação.

Para conferir estas versões (a partir de `projeto_final/`):

```bash
FONTES=aplicacao/ensaio/referencia sh aplicacao/ensaio/conferir.sh
```

O resultado esperado é `falhas: 0   sem código ainda: 0`.
