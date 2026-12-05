# Compiladores

Trabalhos da disciplina de Compiladores (UFPI, Prof. Glauber Dias Gonçalves).
Dupla: Maria Eduarda Farias Gomes e Pedro Henrique Coelho Mendes.

## Projeto final: linguagem Quipo

Quipo é uma linguagem em português para processamento de dados, com fileiras com faixa de índices,
fichas (registros), tipos com faixa de valores, seleção completa (`conforme`), parâmetros `muda` e
receitas com contratos (`exige`, `garante`). O compilador lê o programa da entrada padrão, informa
erros léxicos, sintáticos e semânticos com a linha e, sem erros, imprime o LLVM IR e gera o
executável.

### Para executar

Precisa só do **Python 3** e de um compilador C (**clang** ou **gcc**), que macOS e Linux normalmente
já têm (no macOS, se faltar: `xcode-select --install`). Nenhuma biblioteca precisa ser instalada com
`pip`. Numa máquina sem o clang, a primeira execução baixa sozinha o llvmlite para a pasta `.venv` do
compilador (uma vez só). No Windows, use o WSL.

```bash
git clone https://github.com/DudaGomes/Compiladores.git
cd Compiladores/projeto_final/compilador
python3 testar.py
```

A última linha deve ser `Total: 128 exemplos, 0 falha(s).` Depois, a partir dessa pasta:

| Quero... | Comando |
|---|---|
| compilar um arquivo na forma do trabalho (mostra a IR e gera `./programa`) | `./quipo < teste.qpo` |
| executar o programa gerado | `./programa` |
| compilar e executar de uma vez (só o resultado ou só o erro) | `./quipo -e teste.qpo` |
| digitar o código no terminal e executar | `./quipo -e`, digite, Enter e **Ctrl+D** |
| testar um exemplo pronto | `./quipo -e exemplos/intermediario/erro/03_sintatico_bloco_sem_fechar.qpo` |

O passo a passo, com exemplos de cada tipo de erro e os problemas comuns, está no
[README do compilador](projeto_final/compilador/README.md). No zsh do macOS, `#` no meio da linha
não é comentário: cole só os comandos.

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
| conferir os 3 algoritmos da etapa 3 | `sh ../aplicacao/ensaio/conferir.sh` |

Roteiro e cola da apresentação: `projeto_final/apresentacao/` (`roteiro_etapa2.pdf`, `cola.pdf`).
Prompts da etapa 3: `projeto_final/aplicacao/prompts.md`. Entrega da etapa 2: `projeto_final/quipo_etapa2.zip`.
