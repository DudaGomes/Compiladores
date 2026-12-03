# Compiladores

Trabalhos da disciplina de Compiladores (UFPI, Prof. Glauber Dias Gonçalves).
Dupla: Maria Eduarda Farias Gomes e Pedro Henrique Coelho Mendes.

## Projeto final: linguagem Quipo

Quipo é uma linguagem em português para processamento de dados, com fileiras com faixa de índices,
fichas (registros), tipos com faixa de valores, seleção completa (`conforme`), parâmetros `muda` e
receitas com contratos (`exige`, `garante`). O compilador lê o programa da entrada padrão, informa
erros léxicos, sintáticos e semânticos com a linha e, sem erros, imprime o LLVM IR e gera o
executável com o clang. Não é preciso instalar nada com `pip`.

```bash
cd projeto_final/compilador
./quipo < exemplos/iniciante/ok/01_tipos_basicos.qpo
./programa
python3 testar.py
```

2ª linha: compila, imprime o LLVM IR e gera `./programa` e `programa.ll`; 3ª: executa o programa
(este exemplo não lê entrada); 4ª: roda os 128 exemplos e confere as saídas (a última linha deve ser
`Total: 128 exemplos, 0 falha(s).`). No zsh do macOS, `#` no meio da linha não é comentário: cole só
os comandos.

| Pasta | Conteúdo |
|---|---|
| `projeto_final/especificacao/` | especificação da linguagem (etapa 1, versão entregue de 28 páginas), em HTML e PDF, e as gramáticas ANTLR |
| `projeto_final/compilador/` | compilador (etapa 2): ANTLR 4 + Python, geração de LLVM IR; veja o [README](projeto_final/compilador/README.md) |
| `projeto_final/aplicacao/` | etapa 3: guia da Quipo para LLMs, prompts, ensaio dos algoritmos e a skill `quipo` |
| `projeto_final/apresentacao/` | roteiro da apresentação da etapa 2 (`.md` e `.pdf`), a cola de uma página e a saída real do `demo.sh` |
| `projeto_final/analise/` | análise do enunciado e das propostas de linguagem |
| `tarefa07/` | Tarefa 7: gramáticas ANTLR da linguagem da tarefa |
| `trabalho_final_2026_2_v1.pdf` | enunciado do projeto final |

## Atalhos

| Para | Comando (a partir de `projeto_final/compilador`) |
|---|---|
| ver os testes da apresentação, com nome | `./demo.sh lista` |
| rodar um teste pelo nome | `./demo.sh erro-sintatico` (ou `iniciante`, `intermediario`, `avancado`, `ir`, `todos`...) |
| colar um programa no terminal e rodar | `./quipo -o /tmp/prog && /tmp/prog`, colar o código, Enter e Ctrl+D |
| conferir os 3 algoritmos da etapa 3 | `sh ../aplicacao/ensaio/conferir.sh` |

Roteiro e cola da apresentação: `projeto_final/apresentacao/` (`roteiro_etapa2.pdf`, `cola.pdf`).
Prompts da etapa 3: `projeto_final/aplicacao/prompts.md`. Entrega da etapa 2: `projeto_final/quipo_etapa2.zip`.
