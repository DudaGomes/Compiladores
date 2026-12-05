# Compilador Quipo

Compilador da linguagem **Quipo**, projeto final de Compiladores (DC/UFPI, Prof. Glauber Dias Gonçalves).
Dupla: Maria Eduarda Farias Gomes e Pedro Henrique Coelho Mendes.

O compilador lê um programa Quipo da **entrada padrão** e faz as análises léxica, sintática e semântica. Se houver erro, escreve cada um com a linha na **saída padrão** e termina com código 1. Se não houver, gera o código intermediário **LLVM IR**, imprime a IR na saída padrão e produz um **executável**. A linguagem está definida na especificação entregue (`../especificacao/especificacao_quipo.html` e `Especificacao_Quipo.pdf`, 28 páginas).

```
programa.qpo ─▶ léxico (ANTLR) ─▶ sintático (ANTLR) ─▶ semântico ─▶ LLVM IR ─▶ clang (ou llvmlite + gcc) ─▶ executável
```

---

## 1. Instalação

### 1.1. O que precisa ter na máquina

| Programa | Para quê | Já vem? |
|---|---|---|
| **Python 3.9 ou mais novo** | executar o compilador | macOS e quase todo Linux já têm (`python3 --version`) |
| **clang** *ou* **gcc/cc** | gerar o executável a partir da IR | macOS: `xcode-select --install`; Linux: o `gcc` costuma já estar instalado |
| git (opcional) | baixar o projeto | também dá para baixar o ZIP pelo GitHub |

**Não é preciso instalar nenhuma biblioteca com `pip`.** O ANTLR (`antlr4/`, `gerado/`) e a parte do llvmlite que monta a IR (`vendor/llvmlite/`) já estão dentro do projeto.

- **Com o clang** (macOS e Linux com clang): funciona direto.
- **Sem o clang, mas com gcc/cc** (Linux comum): na **primeira** execução, o `./quipo` cria sozinho a pasta `.venv` e baixa o llvmlite (uns 40 MB, precisa de internet só dessa vez); ele faz o papel do clang. Aparece um aviso `Quipo: esta máquina não tem o clang; preparando...` e depois `Quipo: pronto.`. As execuções seguintes não baixam nada.
- **Sem nenhum dos dois**: o compilador mostra os erros e a IR normalmente, mas avisa que falta o clang e diz como instalar.

Testado no macOS (Apple Silicon, com clang) e no Linux (Arch, x86-64, só com gcc). No Windows, use o WSL (Ubuntu) e siga as instruções do Linux.

### 1.2. Baixar e conferir

```bash
git clone https://github.com/DudaGomes/Compiladores.git
cd Compiladores/projeto_final/compilador
python3 testar.py
```

1ª linha: baixa o projeto (ou baixe o ZIP pelo GitHub e descompacte). 2ª: entra na pasta do compilador (quem recebeu o **ZIP da entrega** `quipo_etapa2.zip`: descompacte e entre na pasta `compilador/`, com `cd compilador`); **todos os comandos deste README são dados a partir dela**. 3ª: compila e executa os 128 exemplos e confere as saídas; leva cerca de 30 s (mais o download do llvmlite, se for a primeira vez numa máquina sem clang). A última linha deve ser:

```
Total: 128 exemplos, 0 falha(s).
```

Se o Linux reclamar que não consegue criar o `.venv` (no Ubuntu/Debian falta o pacote `python3-venv`), o mais simples é instalar o clang: `sudo apt install clang`.

O Java só é necessário para **gerar de novo** o analisador depois de mudar uma gramática `.g4` (`./gerar_parser.sh`); para usar o compilador, não.

Os blocos de comando deste README não têm comentários na mesma linha: no zsh (o terminal padrão do macOS), um `#` no meio da linha **não** é comentário e vira argumento do comando. Cole só os comandos; a explicação de cada um vem logo depois do bloco.

---

## 2. Como executar

### 2.0. Resumo

| Quero... | Comando |
|---|---|
| compilar um arquivo na forma do trabalho (mostra a IR e gera `./programa`) | `./quipo < teste.qpo` |
| executar o programa gerado | `./programa` |
| compilar e executar de uma vez (só o resultado ou só o erro) | `./quipo -e teste.qpo` |
| digitar o código no terminal e executar | `./quipo -e`, digite, Enter e **Ctrl+D** |
| ver as opções | `./quipo --ajuda` |
| rodar todos os exemplos | `python3 testar.py` |

O compilador é o script `./quipo` (que roda o `quipo.py`; `python3 quipo.py` faz o mesmo). Ele lê o programa Quipo da **entrada padrão**, que pode vir de três lugares: do **teclado** (você digita o código no terminal), de um **arquivo** (com `<`) ou de outro comando (com `|`). Há duas formas de usá-lo:

| Forma | O que acontece | Quando usar |
|---|---|---|
| `./quipo` | a forma **pedida no trabalho**: com erro, mostra os erros com a linha; sem erro, **imprime a IR** (LLVM) e gera o executável `./programa` | para mostrar a IR e gerar o executável |
| `./quipo -e` | compila e **já executa**, sem mostrar a IR: aparece **só a saída do programa** ou, se houver erro, **só o erro** | para testar programas e ver os resultados |

### 2.1. Digitar o programa direto no terminal

```bash
./quipo -e
```

O terminal mostra `Digite o programa Quipo; para terminar, tecle Ctrl+D numa linha vazia`. Digite (ou cole) o programa, tecle **Enter** e depois **Ctrl+D**. Se o programa estiver correto, ele é executado no mesmo terminal; se pedir entrada (`pegue_inteiro[]`, `pegue_real[]`...), digite os valores e tecle Enter. Exemplo de uma sessão (o que foi digitado está depois do aviso):

```
$ ./quipo -e
Digite o programa Quipo; para terminar, tecle Ctrl+D numa linha vazia (Ctrl+C cancela).
n é inteiro vale pegue_inteiro[]
mostre["dobro: ", n * 2]
                                          ← aqui foi teclado Ctrl+D
── compilado sem erros; executando (se o programa pedir entrada, digite-a aqui):
21                                        ← entrada digitada para o programa
dobro: 42
```

Com erro, aparece só o erro, e nada é executado:

```
$ ./quipo -e
Digite o programa Quipo; para terminar, tecle Ctrl+D numa linha vazia (Ctrl+C cancela).
x é inteiro vale 1;
Erro léxico na linha 1: ';' não existe na Quipo; escreva uma sentença por linha
```

Para corrigir, rode `./quipo -e` de novo e digite o programa corrigido (a seta ↑ do terminal traz o comando de volta). Para programas maiores, é mais cômodo usar um arquivo (2.2).

Na **forma do trabalho**, digitando o programa:

```bash
./quipo
./programa
```

1ª linha: digite o programa e tecle Ctrl+D; o compilador imprime a IR e gera `./programa` (e `programa.ll`). 2ª linha: executa o programa gerado.

### 2.2. Escrever o programa num arquivo, corrigir e executar

Crie um arquivo com extensão `.qpo` num editor de texto (VS Code, gedit, nano...), salvo em UTF-8. Por exemplo, `soma.qpo`, com um erro proposital na linha 5:

```
v é fileira 1 até 5 de inteiro
soma é inteiro vale 0
conte i em 1 até 5 <<
    v@i recebe pegue_inteiro[]
    soma = soma + v@i
>>
mostre["Soma: ", soma]
```

Compile e execute:

```bash
./quipo -e soma.qpo
```

Como há erro, o programa não chega a executar e aparece só a mensagem, com a linha:

```
Erro sintático na linha 5: '=' só compara; a atribuição é feita com recebe (x recebe 5)
```

Corrija a linha 5 no editor para `soma recebe soma + v@i`, salve e rode **o mesmo comando**. Agora o programa executa e espera os 5 números que lê com `pegue_inteiro[]`; digite `1 2 3 4 5` e Enter:

```
$ ./quipo -e soma.qpo
1 2 3 4 5
Soma: 15
```

A entrada do programa também pode vir de um arquivo ou de um comando, sem digitar:

```bash
./quipo -e soma.qpo < entrada.txt
echo 1 2 3 4 5 | ./quipo -e soma.qpo
```

Na **forma do trabalho**, com o arquivo na entrada padrão:

```bash
./quipo < soma.qpo
echo 1 2 3 4 5 | ./programa
```

1ª linha: imprime a IR e gera `./programa` e `programa.ll` (ou mostra os erros). 2ª linha: executa. `./quipo soma.qpo`, com o arquivo como argumento, faz o mesmo que `./quipo < soma.qpo`.

### 2.3. Opções

```bash
./quipo -o /tmp/soma < soma.qpo
./quipo < soma.qpo > /dev/null
./quipo -o /tmp/soma -e soma.qpo
./quipo --ajuda
```

1ª linha: `-o` escolhe o nome do executável (aqui `/tmp/soma` e a IR em `/tmp/soma.ll`; usar `/tmp` evita deixar executáveis dentro do projeto). 2ª linha: compila sem mostrar a IR na tela. 3ª linha: compila e executa, guardando também o executável e a IR. 4ª linha: mostra o resumo de uso.

### 2.4. O que aparece em cada caso

| Situação | `./quipo` (forma do trabalho) | `./quipo -e` | Código de saída |
|---|---|---|---|
| Programa correto | a IR na saída padrão; cria o executável e o `.ll` | só a saída do programa | 0 (com `-e`, o do programa) |
| Erro léxico, sintático ou semântico | só os erros, na saída padrão: `Erro sintático na linha N: mensagem` | o mesmo | 1 |
| Erro de execução | aparece ao rodar `./programa`, na saída de erro: `Erro de execução na linha N: mensagem` | o que o programa já escreveu e a mensagem do erro | 1 |
| Falta o clang/llvmlite, arquivo inexistente ou erro interno | `Erro interno ...` ou `Erro: ...` | o mesmo | 2 |

- Os erros léxicos e os semânticos são **todos** listados, em ordem de linha; a análise sintática para no primeiro erro. Com erro de compilação nada é gerado, e o executável e o `.ll` de uma compilação anterior com o mesmo nome são apagados (assim, um `./programa` velho não é executado por engano).
- Os erros de execução (índice fora da faixa, divisão por zero, valor fora da faixa de um tipo, exigência não atendida, entrada que acabou...) são escritos pelo próprio programa na **saída de erro**, como manda a especificação.
- No terminal, o começo de cada erro (`Erro sintático na linha 5:`) sai em **vermelho**, e, depois da IR, aparece em **verde** um resumo com o nome do executável e do `.ll` (na saída de erro, para não misturar com a IR). Quando a saída vai para um arquivo ou pipe, o texto é exatamente o da tabela, sem cores; para desligá-las também no terminal, use `NO_COLOR=1 ./quipo ...`.

### 2.5. Problemas comuns

| Sintoma | Causa e solução |
|---|---|
| O terminal fica parado depois de `./quipo` | ele está esperando o programa: digite-o e tecle Ctrl+D (ou Ctrl+C para cancelar) |
| `Erro interno: ... falta o que gera o executável` | a máquina não tem clang nem gcc: instale o clang (seção 1.1) |
| `Quipo: não foi possível preparar o .venv` | sem internet na primeira execução, ou falta o `python3-venv` (Ubuntu/Debian): instale o clang, ou o `python3-venv` e rode de novo |
| erro estranho depois de atualizar o Python | apague a pasta `.venv` (`rm -rf .venv`); ela é criada de novo na próxima execução |
| `python3: command not found` | instale o Python 3 (no Windows, use o WSL) |
| `Permission denied` ao rodar `./quipo` | `chmod +x quipo` |
| `Erro de execução na linha N: entrada acabou` | o programa pediu mais valores do que foram dados na entrada |
| `Erro léxico ... o arquivo não está em UTF-8` | salve o arquivo `.qpo` em UTF-8 no editor |

O arquivo-fonte deve estar em **UTF-8** (também são aceitos UTF-8 com BOM, UTF-16 com BOM e um arquivo inteiro em Latin-1; fins de linha do Windows também). Um arquivo UTF-8 com um byte inválido, por exemplo um comentário colado de outro editor, dá `Erro léxico na linha N: o arquivo não está em UTF-8 (byte 0xFF)`, com a linha do byte.

**Pilha.** No macOS o executável roda com 256 MB de pilha (opção `-Wl,-stack_size` em `quipo.py`, `gera_executavel`), o que dá para recursões de centenas de milhares de níveis. Uma recursão sem fim para com `Erro de execução: pilha esgotada (recursão sem fim ou profunda demais)` e código 1, sem falha de segmentação. No Linux a opção não é usada e vale a pilha padrão (normalmente 8 MB). 

---

## 3. Exemplos

Todos os comandos desta seção podem ser colados no terminal, a partir da pasta do compilador. Os executáveis vão para `/tmp`, para não ficarem dentro do projeto.

### Sucesso

O bloco abaixo cria o arquivo `/tmp/media.qpo` (média de 10 números lidos da entrada), compila e executa:

```bash
cat > /tmp/media.qpo <<'FIM'
v é fileira 1 até 10 de real
conte i em 1 até 10 <<
    v@i recebe pegue_real[]
>>
mostre["Média: ", media_de[v] com 2 casas]
FIM
./quipo -o /tmp/media < /tmp/media.qpo
echo 1 2 3 4 5 6 7 8 9 10 | /tmp/media
```

O `./quipo` imprime o LLVM IR (código de saída 0) e cria `/tmp/media` e `/tmp/media.ll`; o programa imprime:
```
Média: 5.50
```

Com um exemplo que já está na pasta (a entrada no `.in` e a saída esperada no `.esperado`):

```bash
./quipo -o /tmp/tipos < exemplos/iniciante/ok/08_todos_os_tipos_e_operadores.qpo > /dev/null
/tmp/tipos < exemplos/iniciante/ok/08_todos_os_tipos_e_operadores.in
```

### Erro léxico
```
x é inteiro vale 1;
```
```bash
printf 'x é inteiro vale 1;\n' | ./quipo
```
```
Erro léxico na linha 1: ';' não existe na Quipo; escreva uma sentença por linha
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
Erro sintático na linha 2: '=' só compara; a atribuição é feita com recebe (x recebe 5)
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
Erro semântico na linha 3: a condição precisa ser lógica (um número não é verdadeiro nem falso)
```

Nos três casos o compilador termina com código 1 (confira com `echo $?` logo depois) e não cria executável.

### Erros com arquivos da pasta de exemplos

```bash
./quipo < exemplos/intermediario/erro/01_lexico_e_comercial.qpo
./quipo < exemplos/intermediario/erro/03_sintatico_bloco_sem_fechar.qpo
./quipo < exemplos/avancado/erro/07_semantico_tipo_de_argumento.qpo
```

Saídas, uma por comando:
```
Erro léxico na linha 5: '&&' não existe na Quipo; use .e.
Erro sintático na linha 5: o programa terminou antes do esperado: o bloco aberto com '<<' na linha 3 não foi fechado com '>>'
Erro semântico na linha 10: o parâmetro 'n' de 'repete' é inteiro, mas o argumento é texto
```

### Erro de execução

```bash
printf 'tipo Nota é real 0.0 até 10.0\nn é Nota vale pegue_real[]\nmostre[n]\n' > /tmp/nota.qpo
./quipo -o /tmp/nota < /tmp/nota.qpo > /dev/null
echo 7.5 | /tmp/nota
echo 12.5 | /tmp/nota
```

Com 7.5, o programa imprime `7.50`. Com 12.5, compila do mesmo jeito (o valor só é conhecido na execução), mas o programa para na saída de erro, com código 1:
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

Os nomes dos arquivos de `erro/` dizem o tipo do erro (`NN_lexico_...`, `NN_sintatico_...`,
`NN_semantico_...`), e a primeira linha de cada `.qpo` é um comentário que diz qual erro deve
aparecer. Cada um tem um único erro, e o `.esperado` tem uma única mensagem; a exceção são os
`NN_semantico_varios_erros`, que mostram que a análise semântica continua depois do primeiro erro
e informa todos, cada um com a sua linha. Os programas em `ok/` com `erro_execucao` no nome
compilam sem erro e param na execução (divisão por zero, índice fora da faixa, exigência não
atendida, valor fora da faixa); o `.esperado` inclui a mensagem com a linha.

Há **pelo menos 3 exemplos de cada tipo em cada nível** (corretos, erros léxicos, sintáticos e
semânticos):

| Nível | Corretos | Léxicos | Sintáticos | Semânticos | Total |
|---|---|---|---|---|---|
| Iniciante | 11 | 4 | 4 | 16 | 35 |
| Intermediário | 11 | 4 | 6 | 8 | 29 |
| Avançado | 15 | 4 | 5 | 17 | 41 |
| **Total** | **37** | **12** | **15** | **41** | **105** |

Dos corretos, 2 por nível terminam com erro de execução, e cada nível tem um exemplo de vários
erros semânticos (contado na coluna Semânticos). À parte, `especificacao/ok/` tem os 23 programas
da especificação (todos corretos), o que dá **128 exemplos** no total.

Para conferir a contagem:
```bash
cd exemplos && for n in iniciante intermediario avancado; do
  echo "$n: ok=$(ls $n/ok/*.qpo | wc -l) lexico=$(ls $n/erro/*_lexico_*.qpo | wc -l)" \
       "sintatico=$(ls $n/erro/*_sintatico_*.qpo | wc -l) semantico=$(ls $n/erro/*_semantico_*.qpo | wc -l)"
done; cd ..
```

Para rodar todos e conferir as saídas:
```bash
python3 testar.py
python3 testar.py intermediario
```

A 1ª linha roda todos os exemplos; a 2ª, só os que têm `intermediario` no caminho (vale também
`iniciante`, `avancado`, `especificacao`, `erro`, `ok` ou parte de um nome). A última linha mostra o
total, que deve ser `Total: 128 exemplos, 0 falha(s).`

Para cada exemplo em `ok/`, o `testar.py` exige que o compilador termine com código 0 e imprima a
IR, executa o programa com o `.in`, compara a saída (padrão e de erro, juntas) com o `.esperado` e
confere o código de saída do programa (0, ou 1 nos exemplos de erro de execução). Para cada exemplo
em `erro/`, exige código 1 e as mesmas mensagens do `.esperado`. Exemplo sem `.esperado`, compilação
de mais de 60 s, execução de mais de 10 s e filtro que não acha nenhum exemplo contam como falha.

### Demonstração guiada (só para a apresentação)

O script `demo.sh` não faz parte do compilador: ele roda, em passos numerados, as demonstrações
da apresentação (um exemplo correto de cada nível, a IR de um programa pequeno, o erro na saída
padrão, erros léxicos, sintáticos e semânticos, vários erros sem cascata, erros de execução e, no
fim, o `testar.py`), mostrando cada comando antes de executá-lo. Funciona de qualquer pasta e apaga
os arquivos temporários (em `/tmp/quipo_demo_sh`) no fim.

```bash
./demo.sh
./demo.sh 4
./demo.sh 7-
./demo.sh 0
```

1ª linha: todos os passos (1 a 11), com pausa "Enter para continuar" entre eles; 2ª: só o passo 4;
3ª: do passo 7 até o 11; 4ª: confere `python3` e `clang` e lista os passos e os testes com nome. O passo 12 (programa
pedido na hora) só roda com `./demo.sh 12`. A saída real de todos os passos está em
`../apresentacao/demo_saidas.txt`.

Cada passo e cada tipo de erro de cada nível também têm um nome, para escolher o teste na hora:

```bash
./demo.sh lista
./demo.sh erro-sintatico
./demo.sh avancado-erro-lexico iniciante-erro-execucao
./demo.sh intermediario
./demo.sh exemplo exemplos/avancado/ok/05_recursao
```

1ª linha: lista os nomes (por exemplo `entrada-padrao`, `ir`, `saida-padrao`, `erro-lexico`, `erro-semantico`,
`erro-execucao`, `todos` e, para cada nível, `NIVEL-acerto`, `NIVEL-erro-lexico`,
`NIVEL-erro-sintatico`, `NIVEL-erro-semantico` e `NIVEL-erro-execucao`); 2ª: o mesmo que o passo 7;
3ª: dois testes, um depois do outro; 4ª: o nível intermediário inteiro (o acerto e os quatro tipos
de erro, com "Enter para continuar" entre eles); 5ª: mostra e roda qualquer exemplo, como o `testar.py`. Maiúsculas, acentos, `_` e espaço
não importam nos nomes.

---

## 5. Estrutura do projeto

| Arquivo | Conteúdo |
|---|---|
| `quipo` / `quipo.py` | programa principal (sem o clang, usa o llvmlite do `.venv`, criado sozinho na primeira vez): lê a entrada padrão (ou um arquivo, com `-e` compila e executa), chama as 4 fases, imprime os erros ou a IR e chama o clang |
| `gramatica/QuipoLexer.g4` | regras léxicas (ANTLR) |
| `gramatica/QuipoParser.g4` | regras sintáticas (ANTLR) |
| `gerado/` | analisadores léxico e sintático gerados pelo ANTLR (não editar) |
| `fase1_lexica.py` | fase 1: tokens e erros léxicos |
| `fase2_sintatica.py` | fase 2: árvore sintática e mensagens de erro sintático |
| `fase3_semantica.py` | fase 3: escopo, tipos, expressões estáticas e regras do Ada (S1 a S31, cada uma marcada `Sxx` no código: `grep -nw S12 fase3_semantica.py`); anota a árvore |
| `fase4_gerador_llvm.py` | fase 4: tradução da árvore anotada para LLVM IR |
| `ambiente_execucao.c` | biblioteca de execução ligada a todo programa: entrada, saída, verificações (índice, faixa, divisão...), reduções, mensagens de erro de execução e pilha esgotada |
| `tipos.py` | tipos (básico, com faixa, fileira, ficha) e símbolos |
| `testar.py` | executa os exemplos e confere as saídas |
| `demo.sh` | demonstração guiada da apresentação (passos numerados; não é usado pelo compilador) |
| `docs/regras.md` | regras léxicas, sintáticas e semânticas (item a), com as mensagens de erro |
| `docs/traducao.md` | regras de tradução para LLVM IR (item b) |
| `docs/mapa_do_codigo.md` | onde cada construção é tratada: token, regra da gramática, verificação, tradução e rotina de execução; onde nasce cada erro |
| `antlr4/` | runtime Python do ANTLR 4.13.2 (embutido) |
| `vendor/llvmlite/` | parte `ir` do llvmlite 0.50 (Python puro, licença BSD em `LICENSE`), usada para montar a IR |
| `ferramentas/` | o gerador `antlr-4.13.2-complete.jar` |
| `gerar_parser.sh` | gera `gerado/` de novo a partir das gramáticas (requer Java) |

---

## 6. Referência

AHO, Alfred V.; LAM, Monica S.; SETHI, Ravi; ULLMAN, Jeffrey D. *Compiladores: princípios, técnicas e ferramentas*. 2. ed. São Paulo: Pearson Addison-Wesley, 2008. As seções usadas em cada parte estão citadas em `docs/regras.md`, `docs/traducao.md` e `docs/mapa_do_codigo.md`.
