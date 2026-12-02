# Quipo: tradução da árvore sintática para LLVM IR

Este documento atende ao item 3.2(b) do enunciado. A tradução está em `fase4_gerador_llvm.py` (classe `Gerador`). Ela roda só quando as fases 1 a 3 não acharam erro e usa as anotações deixadas pela análise semântica em cada nó (`ctx.t`, `ctx.est`, `ctx.sim`, `ctx.rec`). É uma tradução dirigida pela sintaxe (livro, capítulo 5 e seções 6.4 a 6.6): para cada construção, o gerador emite o trecho de IR das tabelas abaixo.

As referências de seção são a Aho, Lam, Sethi e Ullman, *Compiladores: princípios, técnicas e ferramentas*, 2ª ed. (Pearson, 2008).

---

## 0. Como a IR é montada: `llvmlite.ir`

A IR não é escrita como texto solto. O gerador usa a parte `ir` do **llvmlite 0.50**, uma biblioteca em Python puro que representa a IR como objetos (módulo, função, bloco, instrução) e os imprime no formato textual do LLVM. A cópia está em `vendor/llvmlite/` (cerca de 170 KB), com a licença BSD do projeto em `vendor/llvmlite/LICENSE`, por isso nada é instalado com `pip`. Se houver um llvmlite instalado no sistema, ele é usado no lugar da cópia (`quipo.py` põe `vendor/` no fim do `sys.path`).

**Por que usar.** O `IRBuilder` (`self.b.add`, `self.b.cbranch`, `self.b.phi`...) confere o tipo dos operandos ao montar cada instrução, dá nomes únicos aos registradores e aos blocos e cuida das declarações das funções usadas. Isso evita uma classe de erros chatos de geração por texto (um `%t7` repetido, um `i32` onde se esperava `double`), que só apareceriam no clang.

**O que ele não faz.** O `llvmlite.ir` não otimiza, não escolhe instruções e não sabe nada da Quipo. Todas as decisões de tradução estão em `fase4_gerador_llvm.py`: que tipo LLVM representa cada tipo (`lt`), onde ficam as variáveis (`local`, `declaracao`), quais conferências emitir (`aplica`, `converte`, `binaria`), como ficam os desvios do `quando`, do `conte`, do `conforme` e do curto-circuito. A outra parte do llvmlite (`llvmlite.binding`, que traz o LLVM compilado) **não** vai junto; ela só é usada se o computador não tiver clang e alguém a tiver instalado (seção 5).

---

## 1. Representação dos dados (livro, seções 6.3 e 7.1–7.2)

| Quipo | LLVM IR |
|---|---|
| `inteiro` | `i32` |
| `real` | `double` |
| `lógico` | `i1` |
| `texto` | `i8*` (texto UTF-8 terminado em 0; literais são constantes `private`) |
| tipo com faixa | a representação do tipo-base |
| `ficha Nome` | `%"ficha.nome"`, um struct com um campo por campo da ficha, na ordem da declaração |
| `fileira A até B de T` | `[B−A+1 x T]`; a posição `i` fica no deslocamento `i − A` (endereço = base + (i − A) × largura, seção 6.4.3) |
| parâmetro `fileira` (com ou sem faixa) e fatia | descritor `{ T*, i32 primeiro, i32 último }`, passado por valor: ponteiro para o primeiro elemento e a faixa de índices |
| variável global | `@"qg_nome"`, `global` com `zeroinitializer` (área estática, seção 7.1) |
| variável local (de receita ou de bloco do programa) | `alloca` no bloco de entrada da função (registro de ativação, seção 7.2), mesmo se declarada dentro de um laço, enquanto as locais da função somam até 64 KB (`LIMITE_PILHA`); as que passam disso (fileiras grandes) vão para o heap com `qp_aloca` e são liberadas com `free` antes de cada `ret` (`local` e `devolve`) |
| receita | `define @"qr_nome"(parâmetros..., i32 %linha_chamada)` |
| programa (sentenças do nível do arquivo) | `define i32 @main()` |

Os prefixos `qg_`, `qr_` e `qp_` (biblioteca de execução) evitam colisão com nomes da biblioteca C: uma receita pode se chamar `main` ou `printf`.

**Por que as locais ficam no bloco de entrada.** Um `alloca` dentro de um laço reservaria pilha nova a cada volta. No bloco de entrada, o espaço é reservado uma vez por chamada, e a declaração dentro do laço só refaz a inicialização. **Por que as locais grandes vão para o heap.** Cada chamada recursiva ganha um registro de ativação novo; se uma receita com uma fileira local de 1 MB chamar a si mesma, a pilha acaba em poucas centenas de níveis. Com no máximo 64 KB de locais por chamada na pilha, a recursão vai fundo, e o `free` antes de cada `ret` devolve o que foi para o heap (sem ele, cada chamada deixaria a sua fileira para trás, e a memória do programa cresceria a cada chamada).

---

## 2. Esquema de tradução

### Expressões (`val` e os métodos `v_*`; livro, seções 6.4 e 6.5)

| Quipo | Tradução |
|---|---|
| expressão estática (`ctx.est`) | uma constante: `fileira 1 até TAM * 2` já sai `[10 x i32]`; em `2 + 3 + x`, a parte `2 + 3` já sai como 5 |
| nome | `load` do `alloca` ou do global; constante vira o valor direto |
| `a + b`, `a - b`, `a * b` (inteiros) | `llvm.sadd/ssub/smul.with.overflow.i32` e desvio para `qp_erro_estouro(linha)` se o bit de estouro vier 1 |
| `-a` (inteiro) | `llvm.ssub.with.overflow.i32(0, a)`, com a mesma verificação |
| `+ - *` com real | `sitofp` no lado inteiro (coerção, seção 6.5.2) e `fadd`/`fsub`/`fmul` |
| `a / b` | `sitofp` nos dois lados, conferência `fcmp oeq b, 0.0` → `qp_erro_divisao` (omitida se o divisor é estático e diferente de zero), `fdiv` |
| `a quociente b`, `a resto b` | `qp_quociente`/`qp_resto` (tratam o divisor 0 e o −1, que faria `sdiv` falhar) |
| `a ^ b` | `qp_potencia_inteiro` ou `qp_potencia_real` |
| `< <= > >= = ~=` | `icmp` (inteiros e lógicos), `fcmp` ordenado (reais; `~=` usa `une`), `qp_compara_texto` + `icmp` (textos) |
| `a .e. b`, `a .ou. b` | **curto-circuito** (seção 6.6.2): `br` condicional para o bloco do lado direito e `phi` no fim (`e.dir`/`e.fim`, `ou.dir`/`ou.fim`) |
| `.não. a` | `xor a, true` |
| `v@i` | `qp_indice(i, primeiro, último, "v", linha)` devolve `i − primeiro` ou para o programa; depois `getelementptr`. Índice estático numa fileira com faixa: deslocamento constante, sem chamada |
| `v@(a até b)` | `qp_confere_fatia` e um novo descritor com o ponteiro deslocado em `a − primeiro` e a faixa `a..b` (sem cópia) |
| `p:c` | `getelementptr %ficha, p, 0, k` |
| `f[args]` | argumentos da esquerda para a direita e `call @"qr_f"(args..., i32 linha)` (seção 6.9) |

### Armazenamento (`guarda`, `converte`, `inicializa`)

| Quipo | Tradução |
|---|---|
| `x recebe e` | endereço do alvo (`lugar`, com `qp_indice` se houver `v@i`), depois o valor de `e` e `store`, com `sitofp` se for de inteiro para real |
| destino de tipo com faixa | `qp_confere_inteiro`/`qp_confere_real(v, lo, hi, "Tipo", linha)` antes do `store`; se o valor for estático, já foi conferido na compilação |
| `a recebe b` (fichas) | `load` do struct inteiro e `store` |
| declaração sem `vale` | valor inicial do tipo: 0, 0.0, `""`, `false` ou o limite inferior da faixa; fileiras e fichas são preenchidas elemento a elemento (laço com `phi`) |

### Sentenças (livro, seções 6.6.3 e 6.8)

| Quipo | Blocos e instruções |
|---|---|
| `quando c << A >> contrario << B >>` | `br c, quando, contrario`; os dois terminam em `fim.quando` |
| `durante c << A >>` | `durante.cond` (testa `c`) → `durante.corpo` → volta; `durante.fim` |
| `conte i em a até b pulando p` | `a` e `b` calculados uma vez; `conte.cond` testa `i <= b` (ou `>=` se `p < 0`); `conte.passo` soma com `sadd.with.overflow`: se estourar, o laço termina (o avanço nunca é erro); senão `conte.avanca` guarda e volta |
| `conforme e << sendo ... >>` | um teste por `sendo` (`icmp eq`, ou `sge`/`sle` unidos com `and` para faixas, e os valores unidos com `or`); o primeiro verdadeiro executa o ramo e vai para `fim.conforme` (seção 6.8, aqui como uma sequência de testes) |
| `basta` / `basta quando c` | `br` para o bloco de fim do laço mais interno (pilha `saidas`) |
| `devolva e` | conversão para o tipo do `dá`; se houver `garante`, guarda o valor em `%devolvido`, avalia a condição e desvia para `qp_erro_garante`; `free` das locais no heap e `ret` (`devolve`) |
| fim do corpo sem `devolva` (receita com `dá`) | `qp_erro_sem_devolva(linha_chamada, "nome")` e `unreachable` |
| `exige c` | avaliada na entrada da receita; se falsa, `qp_erro_exige(linha_chamada, "nome")` |
| `mostre[a, b]` / `exiba[...]` | primeiro calcula todos os argumentos, da esquerda para a direita (como em toda chamada); depois, uma chamada `qp_mostra_inteiro`/`qp_mostra_real(v, casas)`/`qp_mostra_texto`/`qp_mostra_logico` por argumento; `mostre` termina com `qp_nova_linha`. Assim um erro de execução num argumento, ou uma receita que também escreve, não deixa uma linha pela metade |

Não foi preciso *backpatching* (seção 6.7): os blocos de destino (`conte.fim`, `fim.quando`) são criados como objetos antes de os desvios serem emitidos, e o LLVM aceita referência a um bloco que aparece depois.

### Receitas e passagem de parâmetros (livro, seção 6.9)

| Parâmetro | Como chega |
|---|---|
| básico ou com faixa, sem `muda` | por valor; a receita copia para um `alloca` (`%n.copia`) |
| básico ou com faixa, com `muda` | ponteiro (`i32*`, `double*`...) para a variável de quem chamou |
| ficha (com ou sem `muda`) | ponteiro para o struct; sem `muda`, quem impede a escrita é a análise semântica |
| fileira (com ou sem `muda`, com ou sem faixa) e fatia | descritor `{T*, i32, i32}` por valor |
| linha da chamada | último parâmetro, escondido: `i32 %linha_chamada` |

Toda receita começa com `call void @qp_confere_pilha()`, que para o programa com "pilha esgotada" antes que a pilha estoure (seção 3).

### SSA e `phi`

O LLVM IR é um código de três endereços tipado em forma SSA: cada registrador recebe valor uma única vez (livro, seção 6.2.4). As variáveis da Quipo mudam de valor, por isso ficam na memória (`alloca`, `load`, `store`); o `phi` aparece no curto-circuito do `.e.`/`.ou.` e nos laços que iniciam fileiras. O compilador chama o clang com `-O0`; com otimização, o passo mem2reg do LLVM promoveria as `alloca` para registradores.

---

## 3. Ambiente de execução (`ambiente_execucao.c`)

É uma pequena biblioteca em C, ligada a todo programa pelo `quipo.py`. Ela faz o que seria longo escrever em IR: ler e validar a entrada, formatar números e escrever as mensagens de erro de execução. Todas as funções começam com `qp_` e recebem a linha do código-fonte quando podem parar o programa.

**A IR não é autocontida.** Ela tem só a declaração (`declare`) dessas funções; o corpo está em C. Por isso `clang programa.ll` sozinho dá "Undefined symbols" (`_qp_confere_inteiro`, `_qp_confere_pilha`...); o executável é sempre gerado por `quipo.py`, que passa os dois arquivos ao clang (seção 5). A divisão de trabalho é: **a IR decide quando conferir** (a chamada a `qp_indice`, o teste do bit de estouro, o desvio do `exige`) e **o C faz a comparação e escreve a mensagem**. Exemplo: "onde o índice é conferido?" → a fase 4 emite `call @qp_indice` em `aplica`; o teste `i < lo || i > hi` está em `ambiente_execucao.c`, `qp_indice`. A tabela completa está em `docs/regras.md`, seção 4.

| Grupo | Funções |
|---|---|
| saída | `qp_mostra_inteiro`, `qp_mostra_real(v, casas)` (printf `%.*f`), `qp_mostra_texto`, `qp_mostra_logico`, `qp_nova_linha`, `qp_fim` (esvazia a saída no fim do `main`) |
| entrada | `qp_pegue_inteiro`, `qp_pegue_real`, `qp_pegue_texto` (uma palavra, até 255 bytes sem partir um caractere), `qp_acabou` |
| verificações | `qp_indice`, `qp_confere_fatia`, `qp_confere_inteiro`, `qp_confere_real` |
| aritmética | `qp_quociente`, `qp_resto`, `qp_potencia_inteiro`, `qp_potencia_real`, `qp_raiz`, `qp_absoluto`, `qp_inteiro_de`, `qp_arredonde`, `qp_tamanho_texto`, `qp_compara_texto` |
| reduções | `qp_soma_*`, `qp_produto_*`, `qp_maior_*`, `qp_menor_*`, `qp_media_*` (inteiro e real), recebendo o ponteiro e o número de elementos |
| erros | `qp_erro_*` (marcadas `noreturn` na IR): esvaziam a saída padrão, escrevem `Erro de execução na linha N: ...` na saída de erro e terminam com código 1 |
| memória e pilha | `qp_aloca` (locais grandes, liberadas com `free`); `qp_confere_pilha`, chamada no início de cada receita, para o programa com `Erro de execução: pilha esgotada (recursão sem fim ou profunda demais)` quando falta menos de 1 MB de pilha; um tratador de `SIGSEGV`/`SIGBUS` (só `write` e `_exit`, que são seguras dentro de um sinal) é a reserva para um estouro que escape dessa conferência. No macOS o executável tem 256 MB de pilha (`-Wl,-stack_size`) |

A mensagem de "pilha esgotada" não tem linha: ela é a mesma para qualquer receita, e o tamanho da pilha é uma propriedade da máquina, não do programa (como o `Storage_Error` do Ada).

---

## 4. Exemplo

```
tipo Mes é inteiro 1 até 12
m é Mes vale pegue_inteiro[]
receita dobro usa n é inteiro dá inteiro exige n >= 0 <<
    devolva n * 2
>>
quando m > 6 .e. dobro[m] < 20 << mostre["segundo semestre"] >>
```

Trecho da IR gerada (`./quipo -o mini < mini.qpo`; é o passo 4 do `demo.sh`):

```llvm
define i32 @"main"()
{
entrada:
  br label %"inicio"
inicio:
  %".2" = call i32 @"qp_pegue_inteiro"(i32 2)
  %".3" = call i32 @"qp_confere_inteiro"(i32 %".2", i32 1, i32 12, i8* ... @".texto" ..., i32 2)
  store i32 %".3", i32* @"qg_m"
  %".5" = load i32, i32* @"qg_m"
  %".6" = icmp sgt i32 %".5", 6
  br i1 %".6", label %"e.dir", label %"e.fim"           ; curto-circuito do .e.
e.dir:
  %".8" = load i32, i32* @"qg_m"
  %".9" = call i32 @"qr_dobro"(i32 %".8", i32 6)        ; 6 = linha da chamada
  %".10" = icmp slt i32 %".9", 20
  br label %"e.fim"
e.fim:
  %".12" = phi  i1 [0, %"inicio"], [%".10", %"e.dir"]
  br i1 %".12", label %"quando", label %"contrario"
...
define i32 @"qr_dobro"(i32 %"n", i32 %"linha_chamada")
{
entrada:
  %"n.copia" = alloca i32
  %"devolvido" = alloca i32
  br label %"inicio"
inicio:
  call void @"qp_confere_pilha"()                       ; recursão sem fim
  store i32 %"n", i32* %"n.copia"
  %".6" = load i32, i32* %"n.copia"
  %".7" = icmp sge i32 %".6", 0                          ; exige n >= 0
  %".8" = xor i1 %".7", -1
  br i1 %".8", label %"erro", label %"ok"
erro:
  call void @"qp_erro_exige"(i32 %"linha_chamada", i8* ... @".texto.1" ...)
  unreachable
ok:
  %".12" = load i32, i32* %"n.copia"
  %".13" = call {i32, i1} @"llvm.smul.with.overflow.i32"(i32 %".12", i32 2)
  %".14" = extractvalue {i32, i1} %".13", 1
  br i1 %".14", label %"erro.1", label %"ok.1"           ; estouro de n * 2
...
```

(Nos trechos marcados com `...`, a IR real tem `getelementptr ([4 x i8], [4 x i8]* @".texto", i32 0, i32 0)`, o ponteiro para o texto `"Mes"`. A IR completa está no fim de `projeto_final/apresentacao/demo_saidas.txt`.)

---

## 5. Do LLVM IR ao executável (`quipo.py`)

1. A IR é impressa na saída padrão e gravada em `<nome>.ll`. Se não houver nem `clang` nem `llvmlite` completo, a IR sai assim mesmo e o compilador termina com código 2 e a instrução de instalação.
2. Se houver `clang` (macOS: Xcode Command Line Tools; Linux: pacote `clang`): `clang -O0 -Wno-override-module <IR> ambiente_execucao.c -lm -o <nome>` (no macOS, mais `-Wl,-stack_size,0x10000000`: 256 MB de pilha), em `gera_executavel`. O triplo do alvo vem de `clang -dumpmachine`.
3. Sem `clang`, mas com o `llvmlite` completo instalado (`pip install llvmlite`): o LLVM do `llvmlite` confere a IR (`verify`), gera o código-objeto para a máquina local e o `cc` faz a ligação com `ambiente_execucao.c`. Nesse caso a IR leva o triplo e o *data layout* da máquina.
4. Se o programa tiver erro de compilação, nada é gerado, e o executável e o `.ll` de uma compilação anterior com o mesmo nome são apagados (`apagar_saidas_antigas`), para que o programa antigo não seja executado por engano.
