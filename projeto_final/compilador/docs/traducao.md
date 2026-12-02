# Quipo: tradução da árvore sintática para LLVM IR

Este documento atende ao item 3.2(b) do enunciado. A tradução está em `fase4_gerador_llvm.py`. Ela roda só quando as fases 1 a 3 não acharam erro e usa as anotações deixadas pela análise semântica em cada nó (`ctx.t`, `ctx.est`, `ctx.sim`, `ctx.rec`). A IR é montada com o `IRBuilder` do `llvmlite` (a parte `ir`, que é Python puro, vai junto em `vendor/llvmlite`).

---

## 1. Representação dos dados

| Quipo | LLVM IR |
|---|---|
| `inteiro` | `i32` |
| `real` | `double` |
| `lógico` | `i1` |
| `texto` | `i8*` (texto UTF-8 terminado em 0; literais são constantes `private`) |
| tipo com faixa | a representação do tipo-base |
| `ficha Nome` | `%"ficha.nome"`, um struct com um campo por campo da ficha, na ordem da declaração |
| `fileira A até B de T` | `[B−A+1 x T]`; a posição `i` fica no deslocamento `i − A` |
| parâmetro `fileira` (com ou sem faixa) e fatia | descritor `{ T*, i32 primeiro, i32 último }`, passado por valor: ponteiro para o primeiro elemento e a faixa de índices |
| variável global | `@"qg_nome"`, `global` com `zeroinitializer` |
| variável local (de receita ou de bloco do programa) | `alloca` no bloco de entrada da função, mesmo se declarada dentro de um laço; acima de 256 KB (fileira grande), `qp_aloca` no heap, porque a pilha tem só alguns MB |
| receita | `define @"qr_nome"(parâmetros..., i32 %linha_chamada)` |
| programa (sentenças do nível do arquivo) | `define i32 @main()` |

Os prefixos `qg_`, `qr_` e `qp_` (biblioteca de execução) evitam colisão com nomes da biblioteca C: uma receita pode se chamar `main` ou `printf`.

---

## 2. Esquema de tradução

### Expressões (`val` e os métodos `v_*`)

| Quipo | Tradução |
|---|---|
| expressão estática (`ctx.est`) | uma constante: `fileira 1 até TAM * 2` já sai `[10 x i32]`; em `2 + 3 + x`, a parte `2 + 3` já sai como 5 |
| nome | `load` do `alloca` ou do global; constante vira o valor direto |
| `a + b`, `a - b`, `a * b` (inteiros) | `llvm.sadd/ssub/smul.with.overflow.i32` e desvio para `qp_erro_estouro(linha)` se o bit de estouro vier 1 |
| `-a` (inteiro) | `llvm.ssub.with.overflow.i32(0, a)`, com a mesma verificação |
| `+ - *` com real | `sitofp` no lado inteiro e `fadd`/`fsub`/`fmul` |
| `a / b` | `sitofp` nos dois lados, conferência `fcmp oeq b, 0.0` → `qp_erro_divisao`, `fdiv` |
| `a quociente b`, `a resto b` | `qp_quociente`/`qp_resto` (tratam o divisor 0 e o −1, que faria `sdiv` falhar) |
| `a ^ b` | `qp_potencia_inteiro` ou `qp_potencia_real` |
| `< <= > >= = ~=` | `icmp` (inteiros e lógicos), `fcmp` ordenado (reais; `~=` usa `une`), `qp_compara_texto` + `icmp` (textos) |
| `a .e. b`, `a .ou. b` | **curto-circuito**: `br` condicional para o bloco do lado direito e `phi` no fim (`e.dir`/`e.fim`, `ou.dir`/`ou.fim`) |
| `.não. a` | `xor a, true` |
| `v@i` | `qp_indice(i, primeiro, último, "v", linha)` devolve `i − primeiro` ou para o programa; depois `getelementptr`. Índice estático numa fileira com faixa: deslocamento constante, sem chamada |
| `v@(a até b)` | `qp_confere_fatia` e um novo descritor com o ponteiro deslocado em `a − primeiro` e a faixa `a..b` (sem cópia) |
| `p:c` | `getelementptr %ficha, p, 0, k` |
| `f[args]` | `call @"qr_f"(args..., i32 linha)` |

### Armazenamento (`guarda`, `converte`, `inicializa`)

| Quipo | Tradução |
|---|---|
| `x recebe e` | `store`, com `sitofp` se for de inteiro para real |
| destino de tipo com faixa | `qp_confere_inteiro`/`qp_confere_real(v, lo, hi, "Tipo", linha)` antes do `store`; se o valor for estático, já foi conferido na compilação |
| `a recebe b` (fichas) | `load` do struct inteiro e `store` |
| declaração sem `vale` | valor inicial do tipo: 0, 0.0, `""`, `false` ou o limite inferior da faixa; fileiras e fichas são preenchidas elemento a elemento (laço com `phi`) |

### Sentenças

| Quipo | Blocos e instruções |
|---|---|
| `quando c << A >> contrario << B >>` | `br c, quando, contrario`; os dois terminam em `fim.quando` |
| `durante c << A >>` | `durante.cond` (testa `c`) → `durante.corpo` → volta; `durante.fim` |
| `conte i em a até b pulando p` | `a` e `b` calculados uma vez; `conte.cond` testa `i <= b` (ou `>=` se `p < 0`); `conte.passo` soma com `sadd.with.overflow`: se estourar, o laço termina (o avanço nunca é erro) |
| `conforme e << sendo ... >>` | um teste por `sendo` (`icmp eq` ou `sge`/`sle` para faixas, unidos com `or`); o primeiro verdadeiro executa o ramo e vai para `fim.conforme` |
| `basta` / `basta quando c` | `br` para o bloco de fim do laço mais interno |
| `devolva e` | conversão para o tipo do `dá`; se houver `garante`, guarda o valor em `%devolvido`, avalia a condição e desvia para `qp_erro_garante`; `ret` |
| fim do corpo sem `devolva` (receita com `dá`) | `qp_erro_sem_devolva(linha_chamada, "nome")` e `unreachable` |
| `exige c` | avaliada na entrada da receita; se falsa, `qp_erro_exige(linha_chamada, "nome")` |
| `mostre[a, b]` / `exiba[...]` | uma chamada `qp_mostra_inteiro`/`qp_mostra_real(v, casas)`/`qp_mostra_texto`/`qp_mostra_logico` por argumento; `mostre` termina com `qp_nova_linha` |

### Receitas e passagem de parâmetros

| Parâmetro | Como chega |
|---|---|
| básico ou com faixa, sem `muda` | por valor; a receita copia para um `alloca` (`%n.copia`) |
| básico ou com faixa, com `muda` | ponteiro (`i32*`, `double*`...) para a variável de quem chamou |
| ficha (com ou sem `muda`) | ponteiro para o struct; sem `muda`, quem impede a escrita é a análise semântica |
| fileira (com ou sem `muda`, com ou sem faixa) e fatia | descritor `{T*, i32, i32}` por valor |
| linha da chamada | último parâmetro, escondido: `i32 %linha_chamada` |

---

## 3. Ambiente de execução (`ambiente_execucao.c`)

É uma pequena biblioteca em C, ligada a todo programa. Ela faz o que seria longo escrever em IR: ler e validar a entrada, formatar números e escrever as mensagens de erro de execução. Todas as funções começam com `qp_` e recebem a linha do código-fonte quando podem parar o programa.

| Grupo | Funções |
|---|---|
| saída | `qp_mostra_inteiro`, `qp_mostra_real(v, casas)` (printf `%.*f`), `qp_mostra_texto`, `qp_mostra_logico`, `qp_nova_linha` |
| entrada | `qp_pegue_inteiro`, `qp_pegue_real`, `qp_pegue_texto` (uma palavra, até 255 bytes sem partir um caractere), `qp_acabou` |
| verificações | `qp_indice`, `qp_confere_fatia`, `qp_confere_inteiro`, `qp_confere_real` |
| aritmética | `qp_quociente`, `qp_resto`, `qp_potencia_inteiro`, `qp_potencia_real`, `qp_raiz`, `qp_absoluto`, `qp_inteiro_de`, `qp_arredonde`, `qp_tamanho_texto`, `qp_compara_texto` |
| reduções | `qp_soma_*`, `qp_produto_*`, `qp_maior_*`, `qp_menor_*`, `qp_media_*` (inteiro e real), recebendo o ponteiro e o número de elementos |
| erros | `qp_erro_*` (marcadas `noreturn`): esvaziam a saída padrão, escrevem `Erro de execução na linha N: ...` na saída de erro e terminam com código 1 |
| memória e pilha | `qp_aloca` (locais grandes); um tratador de `SIGSEGV`/`SIGBUS` instalado antes do `main` troca a falha de segmentação de uma recursão sem fim por `Erro de execução: pilha esgotada` |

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

Trecho da IR gerada (`./quipo -o mini < mini.qpo`):

```llvm
define i32 @"main"()
{
entrada:
  br label %"inicio"
inicio:
  %".2" = call i32 @"qp_pegue_inteiro"(i32 2)
  %".3" = call i32 @"qp_confere_inteiro"(i32 %".2", i32 1, i32 12, i8* ... c"Mes\00" ..., i32 2)
  store i32 %".3", i32* @"qg_m"
  %".5" = load i32, i32* @"qg_m"
  %".6" = icmp sgt i32 %".5", 6
  br i1 %".6", label %"e.dir", label %"e.fim"          ; curto-circuito do .e.
e.dir:
  %".8" = load i32, i32* @"qg_m"
  %".9" = call i32 @"qr_dobro"(i32 %".8", i32 6)       ; 6 = linha da chamada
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
  store i32 %"n", i32* %"n.copia"
  %".5" = load i32, i32* %"n.copia"
  %".6" = icmp sge i32 %".5", 0                         ; exige n >= 0
  %".7" = xor i1 %".6", -1
  br i1 %".7", label %"erro", label %"ok"
erro:
  call void @"qp_erro_exige"(i32 %"linha_chamada", i8* ... c"dobro\00" ...)
  unreachable
ok:
  %".11" = load i32, i32* %"n.copia"
  %".12" = call {i32, i1} @"llvm.smul.with.overflow.i32"(i32 %".11", i32 2)
  %".13" = extractvalue {i32, i1} %".12", 1
  br i1 %".13", label %"erro.1", label %"ok.1"          ; estouro de n * 2
...
```

---

## 5. Do LLVM IR ao executável (`quipo.py`)

1. A IR é impressa na saída padrão e gravada em `<nome>.ll`.
2. Se houver `clang` (macOS: Xcode Command Line Tools; Linux: pacote `clang`): `clang -O0 <nome>.ll ambiente_execucao.c -lm -o <nome>`. O triplo do alvo vem de `clang -dumpmachine`.
3. Sem `clang`, mas com o `llvmlite` completo instalado (`pip install llvmlite`): o LLVM do `llvmlite` confere a IR (`verify`), gera o código-objeto para a máquina local e o `cc` faz a ligação com `ambiente_execucao.c`. Nesse caso a IR leva o triplo e o *data layout* da máquina.
