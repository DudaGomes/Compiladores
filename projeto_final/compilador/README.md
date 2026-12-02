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

Sempre a partir da pasta do compilador. Os blocos de comando abaixo não têm comentários: no zsh
(o terminal padrão do macOS), um `#` no meio da linha **não** é comentário e vira argumento do
comando. Cole só os comandos; a explicação de cada um vem logo depois do bloco.

```bash
./quipo < programa.qpo
./programa < entrada.txt
```

1ª linha: compila; imprime o LLVM IR e gera o executável `./programa` e o arquivo `programa.ll`.
2ª linha: executa o programa compilado.

Opções:

```bash
./quipo -o /tmp/teste < programa.qpo
./quipo < programa.qpo > /dev/null
python3 quipo.py < programa.qpo
```

1ª linha: `-o` escolhe o nome do executável (aqui `/tmp/teste` e `/tmp/teste.ll`; usar `/tmp`
evita deixar executáveis dentro da pasta do compilador). 2ª linha: compila sem mostrar o IR na
tela. 3ª linha: o mesmo que `./quipo`.

Comportamento:

| Situação | Saída padrão | Código de saída |
|---|---|---|
| Programa correto | o LLVM IR gerado (e são criados o executável e o arquivo `.ll`) | 0 |
| Erro de compilação | `Erro léxico\|sintático\|semântico na linha N: mensagem` | 1 |
| Falha ao chamar o clang | `Erro interno ...` | 2 |

Erros léxicos e semânticos são todos listados; a análise sintática para no primeiro erro.
Erros que só aparecem com o programa rodando (índice fora da faixa, divisão por zero, ...) são
escritos pelo próprio programa: `Erro de execução na linha N: ...`, com código de saída 1.

O arquivo-fonte deve estar em **UTF-8** (também são aceitos UTF-16 com marca de início e um
arquivo inteiro em Latin-1). Um arquivo UTF-8 com um byte inválido, por exemplo um comentário
colado de outro editor, dá `Erro léxico na linha N: o arquivo não está em UTF-8`, com a linha do
byte.

Limite de pilha: o executável roda com pilha de 256 MB no macOS (opção `-Wl,-stack_size` em
`quipo.py:gerar_executavel`). Uma recursão de milhões de níveis, ou uma recursão em receita com
várias fileiras locais grandes, esgota essa pilha; o sistema operacional então encerra o programa
(Segmentation fault/Bus error, código 138/139), sem a mensagem "Erro de execução", como em C. No
Linux a opção não é usada e vale a pilha padrão (normalmente 8 MB), então o limite é menor. O
compilador foi testado no macOS (Apple Silicon); os exemplos corretos também foram conferidos
com a IR compilada para x86_64 (`clang -target x86_64-apple-macos11`).

---

## 3. Exemplos

Todos os comandos desta seção podem ser colados no terminal, a partir da pasta do compilador.
Os executáveis vão para `/tmp`, para não ficarem dentro do projeto.

### Sucesso

O bloco abaixo cria o arquivo `/tmp/media.qpo` (média de 10 números lidos da entrada), compila e
executa:

```bash
cat > /tmp/media.qpo <<'FIM'
soma é real vale 0
conte i em 1 até 10 <<
    soma recebe soma + pegue_real[]
>>
mostre["Média: ", soma / 10]
FIM
./quipo -o /tmp/media < /tmp/media.qpo
echo 1 2 3 4 5 6 7 8 9 10 | /tmp/media
```

O `./quipo` imprime o LLVM IR (código de saída 0) e cria `/tmp/media` e `/tmp/media.ll`; o
programa imprime:
```
Média: 5.50
```

Com um exemplo que já está na pasta (`exemplos/iniciante/ok/04_fileiras_e_reducoes.qpo`, com a
entrada no `.in` e a saída esperada no `.esperado`):

```bash
./quipo -o /tmp/vendas < exemplos/iniciante/ok/04_fileiras_e_reducoes.qpo
/tmp/vendas < exemplos/iniciante/ok/04_fileiras_e_reducoes.in
```

### Erro léxico
```
x é inteiro vale 1;
```
```bash
printf 'x é inteiro vale 1;\n' | ./quipo
```
```
Erro léxico na linha 1: ';' não existe na Quipo: escreva uma sentença por linha
```

### Erro sintático
```
x é inteiro vale 1
x = 5
```
```bash
printf 'x é inteiro vale 1\nx = 5\n' | ./quipo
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
```bash
printf 'v é fileira 1 até 3 de real\nv@4 recebe 1.0\nquando 3 << mostre[1] >>\n' | ./quipo
```
```
Erro semântico na linha 2: índice 4 fora da faixa 1 até 3 da fileira 'v'
Erro semântico na linha 3: a condição de 'quando' precisa ser lógica, mas é inteiro
```

Nos três casos o compilador termina com código 1 (confira com `echo $?` logo depois) e não cria
executável.

### Erros com arquivos da pasta de exemplos

```bash
./quipo < exemplos/iniciante/erro/04_lexico_igual_duplo.qpo
./quipo < exemplos/intermediario/erro/03_sintatico_bloco_sem_fechar.qpo
./quipo < exemplos/avancado/erro/07_semantico_tipo_de_argumento.qpo
```

Saídas, uma por comando:
```
Erro léxico na linha 3: '==' não existe na Quipo: use '=' para comparar
Erro sintático na linha 5: fim do programa inesperado: o bloco aberto com '<<' na linha 3 não foi fechado com '>>'
Erro semântico na linha 10: o parâmetro 'n' de 'repete' é inteiro, mas o valor é texto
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

Os nomes dos arquivos de `erro/` dizem o tipo do erro (`NN_lexico_...`, `NN_sintatico_...`,
`NN_semantico_...`), e a primeira linha de cada `.qpo` é um comentário que explica qual erro deve
aparecer. Os exemplos em `ok/` com `erro_execucao` no nome compilam sem erro e param na execução
(divisão por zero, índice fora da faixa, exigência não atendida, valor fora da faixa), mostrando a
linha do erro.

Há **pelo menos 3 exemplos de cada tipo em cada nível** (corretos, erros léxicos, sintáticos e
semânticos):

| Nível | Corretos | Léxicos | Sintáticos | Semânticos | Total |
|---|---|---|---|---|---|
| Iniciante | 8 | 4 | 4 | 14 | 30 |
| Intermediário | 8 | 4 | 5 | 7 | 24 |
| Avançado | 10 | 4 | 5 | 16 | 35 |
| **Total** | **26** | **12** | **14** | **37** | **89** |

Para conferir a contagem:
```bash
cd exemplos && for n in iniciante intermediario avancado; do
  echo "$n: ok=$(ls $n/ok/*.qpo | wc -l) lexico=$(ls $n/erro/*_lexico_*.qpo | wc -l)" \
       "sintatico=$(ls $n/erro/*_sintatico_*.qpo | wc -l) semantico=$(ls $n/erro/*_semantico_*.qpo | wc -l)"
done
```

Para rodar todos e conferir as saídas:
```bash
python3 testar.py
python3 testar.py iniciante
```

1ª linha: roda todos os níveis; 2ª: só os exemplos cujo caminho contém `iniciante` (vale também
`intermediario`, `avancado`, `erro`, `ok` ou parte de um nome).

Para cada exemplo em `ok/`, o `testar.py` exige que o compilador termine com código 0 e imprima a
IR, executa o programa com o `.in`, compara a saída com o `.esperado` e confere o código de saída
do programa (0, ou 1 nos exemplos de erro de execução). Para cada exemplo em `erro/`, exige código
1 e as mesmas mensagens do `.esperado`. A última linha mostra o total; um filtro que não encontra
nenhum exemplo é avisado e conta como falha.

### Demonstração guiada (só para a apresentação)

O script `demo.sh` não faz parte do compilador: ele roda, em passos numerados, as demonstrações
da apresentação (um exemplo correto de cada nível, um erro léxico, um sintático, um semântico,
erros de execução, a IR de um programa pequeno e, no fim, o `testar.py`), mostrando cada comando
antes de executá-lo. Funciona de qualquer pasta e apaga os executáveis temporários no fim.

```bash
./demo.sh
./demo.sh 4
./demo.sh 0
```

1ª linha: todos os passos (1 a 12), com pausa "Enter para continuar" entre eles; 2ª: só o passo 4;
3ª: confere `python3` e `clang` e lista os passos. A cola de uma página com a ordem da
apresentação está em `../apresentacao/cola.pdf`.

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
| `fase3_semantica.py` | fase 3: regras semânticas S1–S27 (cada uma marcada `Sxx` no código; procure com `grep -nw S12 fase3_semantica.py`) |
| `fase4_gerador_llvm.py` | fase 4: tradução da árvore anotada para LLVM IR |
| `ambiente_execucao.py` | rotinas de apoio em LLVM IR (entrada, saída, erros de execução, reduções) |
| `tabela_simbolos.py`, `tipos.py` | tabela de símbolos encadeada e expressões de tipo |
| `erros.py` | exceção `ErroCompilacao`, comum às fases de análise |
| `docs/mapa_do_codigo.md` | onde cada construção da linguagem é tratada, fase por fase |
| `testar.py` | executa os exemplos |
| `demo.sh` | demonstração guiada da apresentação (passos numerados; não é usado pelo compilador) |
| `docs/regras.md` | regras léxicas, sintáticas e semânticas |
| `docs/traducao.md` | regras de tradução para LLVM IR |
| `antlr4/`, `ferramentas/` | biblioteca de execução do ANTLR e o gerador `antlr-4.13.2-complete.jar` |
| `gerar_parser.sh` | regera `gerado/` a partir das gramáticas (requer Java) |

---

## 6. Referência

Aho, Lam, Sethi e Ullman, *Compiladores: princípios, técnicas e ferramentas*, 2ª ed. As seções
usadas em cada parte estão citadas em `docs/regras.md` e `docs/traducao.md`.
