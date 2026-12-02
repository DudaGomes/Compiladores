# Compilador Quipo

Compilador da linguagem **Quipo**, projeto final de Compiladores (DC/UFPI, Prof. Glauber Dias Gonçalves).
Dupla: Maria Eduarda Farias Gomes e Pedro Henrique Coelho Mendes.

O compilador lê um programa Quipo da **entrada padrão** e faz as análises léxica, sintática e semântica. Se houver erro, escreve cada um com a linha na **saída padrão** e termina com código 1. Se não houver, gera o código intermediário **LLVM IR**, imprime a IR na saída padrão e produz um **executável**.

```
programa.qpo ─▶ léxico (ANTLR) ─▶ sintático (ANTLR) ─▶ semântico ─▶ LLVM IR ─▶ clang ─▶ executável
```

---

## 1. Pré-requisitos

| Programa | Para quê | Como instalar |
|---|---|---|
| Python 3.9 ou mais novo | executar o compilador | macOS: já vem (`/usr/bin/python3`) ou `brew install python`; Linux: `sudo apt install python3` |
| clang | transformar o LLVM IR em executável | macOS: `xcode-select --install`; Linux: `sudo apt install clang` |
| Java 11 ou mais novo (opcional) | só para **gerar de novo** o analisador depois de mudar uma gramática `.g4` | `brew install openjdk` / `sudo apt install default-jre` |

**Nenhuma biblioteca precisa ser instalada com `pip`.** A biblioteca de execução do ANTLR 4.13.2 está em `antlr4/`, os analisadores gerados em `gerado/` e a parte `ir` do llvmlite 0.50, que monta a IR e é Python puro, em `vendor/llvmlite/`.

Num Linux sem clang, também funciona com o llvmlite completo: `pip install llvmlite` e um `cc`/`gcc`. Nesse caso, o LLVM do próprio llvmlite gera o código de máquina.

Para conferir:
```bash
python3 --version
clang --version
python3 testar.py          # deve terminar com: Total: 114 exemplos, 0 falha(s).
```

---

## 2. Como compilar e executar

Sempre a partir da pasta do compilador:

```bash
./quipo < programa.qpo            # compila: imprime o LLVM IR e gera ./programa e programa.ll
./programa < entrada.txt          # executa o programa compilado
```

Opções:

```bash
./quipo -o media < media.qpo        # escolhe o nome do executável (./media e media.ll)
./quipo < programa.qpo > /dev/null  # compila sem mostrar a IR na tela
python3 quipo.py < programa.qpo     # o mesmo que ./quipo
```

Comportamento:

| Situação | Saída padrão | Código de saída |
|---|---|---|
| Programa correto | a IR gerada (e são criados o executável e o arquivo `.ll`) | 0 |
| Erro de compilação | `Erro léxico\|sintático\|semântico na linha N: mensagem` | 1 |
| Falta o clang, ou erro interno | `Erro interno ...` | 2 |

Os erros léxicos e os semânticos são todos listados; a análise sintática para no primeiro erro.
Os erros que só aparecem com o programa rodando (índice fora da faixa, divisão por zero, valor fora da faixa de um tipo, exigência não atendida...) são escritos pelo próprio programa na **saída de erro**: `Erro de execução na linha N: ...`, com código de saída 1.

### Teste rápido (por exemplo, um programa passado na hora)

```bash
cat > teste.qpo          # cole ou digite o programa e termine com Ctrl+D
./quipo -o teste < teste.qpo > /dev/null && ./teste
```

Se houver erro de compilação, ele aparece na tela; se não, o programa roda. A IR fica em `teste.ll`.

---

## 3. Exemplos

### Sucesso
`media.qpo`:
```
v é fileira 1 até 10 de real
conte i em 1 até 10 <<
    v@i recebe pegue_real[]
>>
mostre["Média: ", media_de[v] com 2 casas]
```
```bash
./quipo -o media < media.qpo        # imprime o LLVM IR
echo 1 2 3 4 5 6 7 8 9 10 | ./media
```
```
Média: 5.50
```

### Erro léxico
```
x é inteiro vale 1;
```
```
Erro léxico na linha 1: ';' não existe na Quipo; escreva uma sentença por linha
```

### Erro sintático
```
x é inteiro vale 1
x = 5
```
```
Erro sintático na linha 2: '=' só compara; a atribuição é feita com recebe (x recebe 5)
```

### Erro semântico
```
v é fileira 1 até 3 de real
v@4 recebe 1.0
quando 3 << mostre[1] >>
```
```
Erro semântico na linha 2: índice 4 fora da faixa 1 até 3 da fileira 'v'
Erro semântico na linha 3: a condição precisa ser lógica (um número não é verdadeiro nem falso)
```

### Erro de execução
```
tipo Nota é real 0.0 até 10.0
n é Nota vale pegue_real[]
```
```bash
echo 12.5 | ./programa
```
```
Erro de execução na linha 2: valor 12.5 fora da faixa 0.0 até 10.0 do tipo 'Nota'
```

Mais exemplos, com entrada e saída esperada, estão em `exemplos/` (seção 4).

---

## 4. Exemplos organizados e testes

```
exemplos/
  iniciante/      declaração, operações, entrada e saída: todos os operadores e tipos
  intermediario/  atribuição, condicional (quando, conforme) e repetição (durante, conte, basta)
  avancado/       receitas com tipos básicos e derivados, escopo local e global, muda, contratos, fatias
  especificacao/  os 23 programas da especificação da linguagem
     ok/    programas corretos:   nome.qpo, nome.in (entrada), nome.esperado (saída do programa)
     erro/  programas com erro:   nome.qpo, nome.esperado (mensagens do compilador)
```

Os programas em `ok/` com nome `*_erro_execucao_*` compilam e param com um erro de execução; o `.esperado` inclui a mensagem.

Para rodar todos e conferir as saídas:
```bash
python3 testar.py                 # todos os níveis
python3 testar.py intermediario   # um nível
```

---

## 5. Estrutura do projeto

| Arquivo | Conteúdo |
|---|---|
| `quipo` / `quipo.py` | programa principal: lê a entrada padrão, chama as 4 fases, o clang e imprime a IR |
| `gramatica/QuipoLexer.g4` | regras léxicas (ANTLR) |
| `gramatica/QuipoParser.g4` | regras sintáticas (ANTLR) |
| `gerado/` | analisadores léxico e sintático gerados pelo ANTLR (não editar) |
| `fase1_lexica.py` | fase 1: tokens e erros léxicos |
| `fase2_sintatica.py` | fase 2: árvore sintática e mensagens de erro sintático |
| `fase3_semantica.py` | fase 3: escopo, tipos, expressões estáticas e regras do Ada; anota a árvore |
| `fase4_gerador_llvm.py` | fase 4: tradução da árvore anotada para LLVM IR |
| `ambiente_execucao.c` | biblioteca de execução ligada a todo programa (entrada, saída, verificações, reduções, erros de execução) |
| `tipos.py` | tipos (básico, com faixa, fileira, ficha) e símbolos |
| `testar.py` | executa os exemplos e confere as saídas |
| `docs/regras.md` | regras léxicas, sintáticas e semânticas (item a) |
| `docs/traducao.md` | regras de tradução para LLVM IR (item b) |
| `docs/mapa_do_codigo.md` | onde cada construção da linguagem é tratada, fase por fase |
| `antlr4/`, `vendor/llvmlite/`, `ferramentas/` | bibliotecas embutidas e o gerador `antlr-4.13.2-complete.jar` |
| `gerar_parser.sh` | gera `gerado/` de novo a partir das gramáticas (requer Java) |
