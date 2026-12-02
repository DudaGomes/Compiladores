# Mapa do código: onde cada coisa é feita

Para responder rápido a "onde isso é feito?". No editor, `Cmd+P` (ou `Ctrl+P`) abre o arquivo e `Cmd+Shift+O` leva à função. No terminal, `grep -n "def conforme" *.py` mostra o arquivo e a linha.

```
programa.qpo ─► fase1_lexica.py ─► fase2_sintatica.py ─► fase3_semantica.py ─► fase4_gerador_llvm.py ─► clang
                 tokens              árvore (ANTLR)        árvore anotada          LLVM IR                 + ambiente_execucao.c
```

| Arquivo | O que tem |
|---|---|
| `quipo.py` | `main`: lê a entrada padrão, chama as fases, imprime os erros ou a IR, chama o clang (`gera_executavel`) |
| `fase1_lexica.py` | `tokens` (normaliza NFC e lê os tokens), `erros_lexicos` (mensagens com sugestão) |
| `fase2_sintatica.py` | `analisa` (monta a árvore), `explica` (escolhe a mensagem do erro sintático), `fim_do_programa` (bloco sem `>>`) |
| `fase3_semantica.py` | classe `Analisador`: escopo, tipos, expressões estáticas e regras do Ada |
| `fase4_gerador_llvm.py` | classe `Gerador`: tradução para LLVM IR |
| `tipos.py` | tipos (`Basico`, `Faixa`, `Fileira`, `Ficha`), `Simbolo`, `Receita`, `normaliza` |
| `ambiente_execucao.c` | biblioteca de execução: entrada, saída, verificações, reduções, mensagens de erro de execução |
| `gramatica/*.g4` | regras léxicas e sintáticas (ANTLR) |
| `gerado/` | analisadores gerados pelo ANTLR (não editar; `./gerar_parser.sh` gera de novo) |
| `antlr4/`, `vendor/llvmlite/` | bibliotecas embutidas (ANTLR 4.13.2 e a parte `ir` do llvmlite 0.50) |

---

## 1. Construções da linguagem

| Construção | Semântica (`fase3_semantica.py`) | Tradução (`fase4_gerador_llvm.py`) |
|---|---|---|
| `tipo Nome é inteiro A até B` | `decl_tipo` | (nenhuma: só conferências nos `store`) |
| `ficha Nome << ... >>` | `decl_ficha` | `lt` (cria o struct) |
| `x é T vale e` / `fixo em` | `declaracao`, `compativel` | `declaracao`, `guarda`, `inicializa` |
| `fileira A até B de T` | `tipo` | `lt` (array), `inicializa` |
| `alvo recebe e` | `atribuicao`, `alvo`, `pode_alterar` | `atribuicao`, `lugar`, `guarda` |
| `v@i`, `v@(a até b)`, `p:c` | `seletores`, `indice` | `lugar`, `aplica`, `indice` |
| `quando ... contrario ...` | `condicional`, `condicao` | `condicional` |
| `conforme ... sendo ...` | `conforme` (sobreposição e cobertura) | `conforme` |
| `durante c << >>` | `durante` | `durante` |
| `conte i em a até b pulando p` | `conte` | `conte` |
| `basta` / `basta quando c` | `interrupcao` | `interrupcao` (pilha `saidas`) |
| `receita ... usa ... dá ... exige ... garante` | `decl_receita` | `receita`, `tipo_param` |
| `devolva e` | `retorno` | `retorno` (garante e `ret`) |
| `f[args]` | `chamada`, `argumento_receita` | `chamada` (descritor de fileira, ponteiros de `muda`) |
| nativas (`mostre`, `soma_de`...) | `nativa` | `nativa` |

## 2. Expressões (item II), da precedência mais fraca para a mais forte

| Regra da gramática | Semântica | Tradução |
|---|---|---|
| `ou`, `e` | `e_logica` | `v_logica` (curto-circuito com `phi`) |
| `nao` | `e_nao` | `v_nao` |
| `igualdade`, `relacional` | `e_igualdade`, `e_relacional` | `v_comparacao` |
| `aditiva`, `mult` | `e_aritmetica`, `calcula` (parte estática) | `v_aritmetica`, `binaria` |
| `unaria` | `e_unaria` | `v_unaria`, `negativo_inteiro` |
| `potencia` | `e_potencia`, `potencia` | `v_potencia` |
| `posfixa` | `e_posfixa`, `seletores` | `v_posfixa`, `lugar_expr` |
| `primaria` | `e_primaria` | `v_primaria`, `const` |

## 3. Funções nativas (item III)

| Nativa | Semântica | Tradução | Biblioteca |
|---|---|---|---|
| `mostre`, `exiba`, `com N casas` | `nativa` | `nativa` | `qp_mostra_*`, `qp_nova_linha` |
| `pegue_inteiro`, `pegue_real`, `pegue_texto`, `acabou` | `nativa` | `nativa` | `qp_pegue_*`, `qp_acabou` |
| `soma_de`, `produto_de`, `maior_de`, `menor_de`, `media_de` | `nativa` (`REDUCOES`) | `nativa` | `qp_soma_inteiro`, `qp_media_real`... |
| `tamanho`, `primeiro_indice`, `ultimo_indice` | `nativa` | `nativa`, `tamanho_vista` | `qp_tamanho_texto` |
| `raiz`, `absoluto`, `inteiro_de`, `arredonde` | `nativa` | `nativa` | `qp_raiz`, `qp_absoluto`, `fabs`, `qp_inteiro_de`, `qp_arredonde` |

## 4. Erros: onde cada mensagem nasce

| Tipo | Onde |
|---|---|
| Erro léxico | `fase1_lexica.py`, `erros_lexicos` (tokens `ERRO_*` da gramática) |
| Erro sintático | `fase2_sintatica.py`, `explica` e `fim_do_programa` |
| Erro semântico | `fase3_semantica.py`, `Analisador.erro` (chamado pelas regras) |
| Erro de execução | `ambiente_execucao.c`, `qp_erro*`, chamadas pela IR gerada (`falha_se` em `fase4_gerador_llvm.py`) |
| Erro interno (não deveria acontecer) | `quipo.py`: mensagem curta e código 2, sem rastro do Python |

## 5. Estruturas de dados

| Estrutura | Onde | Para quê |
|---|---|---|
| `Analisador.escopos` | `fase3_semantica.py` | pilha de dicionários; `escopos[0]` é o global |
| `Analisador.tipos` | `fase3_semantica.py` | espaço de nomes dos tipos com faixa e fichas |
| `Simbolo`, `Receita` | `tipos.py` | variável, constante, parâmetro, variável de conte; receita (parâmetros, retorno) |
| anotações `ctx.t`, `ctx.est`, `ctx.sim`, `ctx.rec` | nós da árvore do ANTLR | passam o resultado da fase 3 para a fase 4 |
| `Ponteiro`, `Vista` | `fase4_gerador_llvm.py` | lugar de um valor; lugar de uma fileira (ponteiro, primeiro, último) |
| `Gerador.saidas` | `fase4_gerador_llvm.py` | blocos de fim dos laços abertos, para o `basta` |
