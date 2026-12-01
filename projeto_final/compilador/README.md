# Compilador Quipo

Compilador da linguagem **Quipo**, projeto final de Compiladores (DC/UFPI, Prof. Glauber Dias Gonçalves).
Dupla: Maria Eduarda Farias Gomes e Pedro Henrique Coelho Mendes.

O compilador lê um programa Quipo da **entrada padrão**, faz as análises léxica, sintática e
semântica e, se não houver erro, gera o código intermediário **LLVM IR**, imprime esse IR na saída
padrão e produz um **executável** com o `clang`.

```
programa.qpo ─▶ léxico (ANTLR) ─▶ sintático (ANTLR) ─▶ semântico ─▶ LLVM IR ─▶ clang ─▶ executável
```

---

## 1. Pré-requisitos

| Programa | Para quê | Como instalar |
|---|---|---|
| Python 3.8 ou mais novo | executar o compilador | macOS: já vem ou `brew install python`; Linux: `sudo apt install python3` |
| clang (LLVM 15 ou mais novo) | transformar o LLVM IR em executável | macOS: `xcode-select --install`; Linux: `sudo apt install clang` |
| Java 11 ou mais novo (opcional) | só para **regerar** o analisador depois de mudar uma gramática `.g4` | `brew install openjdk` / `sudo apt install default-jre` |

**Nenhuma biblioteca precisa ser instalada com `pip`**: a biblioteca de execução do ANTLR 4.13.2
para Python já está na pasta `antlr4/`, e os analisadores gerados estão em `gerado/`.

Para conferir:
```bash
python3 --version
clang --version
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
./quipo -o media < media.qpo      # escolhe o nome do executável (./media e media.ll)
./quipo < programa.qpo > /dev/null  # compila sem mostrar o IR na tela
python3 quipo.py < programa.qpo   # o mesmo que ./quipo
```

Comportamento:

| Situação | Saída padrão | Código de saída |
|---|---|---|
| Programa correto | o LLVM IR gerado (e são criados o executável e o arquivo `.ll`) | 0 |
| Erro de compilação | `Erro léxico\|sintático\|semântico na linha N: mensagem` | 1 |
| Falha ao chamar o clang | `Erro interno ...` | 2 |

Erros léxicos e semânticos são todos listados; a análise sintática para no primeiro erro.
Erros que só aparecem com o programa rodando (índice fora da faixa, divisão por zero, ...) são
escritos pelo próprio programa: `Erro de execução na linha N: ...`, com código de saída 1.

---

## 3. Exemplos

### Sucesso
`media.qpo`:
```
soma é real vale 0
conte i em 1 até 10 <<
    soma recebe soma + pegue_real[]
>>
mostre["Média: ", soma / 10]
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
Erro léxico na linha 1: ';' não existe na Quipo: escreva uma sentença por linha
```

### Erro sintático
```
x é inteiro vale 1
x = 5
```
```
Erro sintático na linha 2: para atribuir use 'recebe' (o '=' só compara)
```

### Erro semântico
```
v é fileira 1 até 3 de real
v@4 recebe 1.0
quando 3 << mostre[1] >>
```
```
Erro semântico na linha 2: índice 4 fora da faixa 1 até 3 da fileira 'v'
Erro semântico na linha 3: a condição de 'quando' precisa ser lógica, mas é inteiro
```

Mais exemplos, com entrada e saída esperada, estão em `exemplos/` (seção 4).

---

## 4. Exemplos organizados e testes

```
exemplos/
  iniciante/      declaração, operações, entrada e saída: todos os operadores e tipos
  intermediario/  atribuição, condicional e repetição
  avancado/       receitas com tipos básicos e derivados, escopo local e global
     ok/    programas corretos:   nome.qpo, nome.in (entrada), nome.esperado (saída)
     erro/  programas com erro:   nome.qpo, nome.esperado (mensagens do compilador)
```

Para rodar todos e conferir as saídas:
```bash
python3 testar.py               # todos os níveis
python3 testar.py iniciante     # um nível
```

---

## 5. Estrutura do projeto

| Arquivo | Conteúdo |
|---|---|
| `quipo` / `quipo.py` | programa principal: lê a entrada padrão, chama as 4 fases, o clang e imprime o IR |
| `gramatica/QuipoLexer.g4` | regras léxicas (ANTLR) |
| `gramatica/QuipoParser.g4` | regras sintáticas (ANTLR) |
| `gerado/` | analisador léxico e sintático gerados pelo ANTLR (não editar) |
| `fase1_lexica.py` | fase 1: tokens e erros léxicos |
| `fase2_sintatica.py` | fase 2: árvore sintática e mensagens de erro sintático |
| `fase3_semantica.py` | fase 3: regras semânticas S1–S27 (marcadas `Regra Sxx` no código) |
| `fase4_gerador_llvm.py` | fase 4: tradução da árvore anotada para LLVM IR |
| `ambiente_execucao.py` | rotinas de apoio em LLVM IR (entrada, saída, erros de execução, reduções) |
| `tabela_simbolos.py`, `tipos.py` | tabela de símbolos encadeada e expressões de tipo |
| `erros.py` | exceção `ErroCompilacao`, comum às fases de análise |
| `docs/mapa_do_codigo.md` | onde cada construção da linguagem é tratada, fase por fase |
| `testar.py` | executa os exemplos |
| `docs/regras.md` | regras léxicas, sintáticas e semânticas |
| `docs/traducao.md` | regras de tradução para LLVM IR |
| `antlr4/`, `ferramentas/` | biblioteca de execução do ANTLR e o gerador `antlr-4.13.2-complete.jar` |
| `gerar_parser.sh` | regera `gerado/` a partir das gramáticas (requer Java) |
