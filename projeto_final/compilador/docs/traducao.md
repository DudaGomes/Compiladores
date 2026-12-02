# Quipo: tradução da árvore sintática para LLVM IR

Este documento atende ao item 3.2(b) do enunciado. A tradução é dirigida pela sintaxe: o gerador
(`fase4_gerador_llvm.py`) percorre a árvore já anotada pela análise semântica (cada expressão tem seu tipo
e, se for constante, seu valor) e emite, para cada construção, o trecho de LLVM IR da tabela abaixo.
As referências são ao livro *Compiladores: princípios, técnicas e ferramentas* (Aho et al., 2ª ed.).

## 1. Representação dos dados (seções 6.3 e 7.1–7.2)

| Quipo | LLVM IR | Observação |
|---|---|---|
| `inteiro` | `i32` | |
| `real` | `double` | literais em hexadecimal exato (`0x400C000000000000` = 3.5) |
| `logico` | `i1` | `verdade` = `true` |
| `texto` | `ptr` | string C em UTF-8; literais viram constantes `@.txt.N` |
| tipo com faixa | o tipo-base | a faixa é verificada a cada armazenamento |
| `fileira A até B de T` | `[N x T]`, N = B − A + 1 | posição `i` fica no deslocamento `i − A` |
| `ficha Nome` | `%ficha.Nome.k = type { ... }` (k = ordem da ficha no arquivo) | campos na ordem de declaração |
| variável global | `@g.nome.N = global T zeroinitializer` | área estática; o valor inicial do tipo é gravado no começo de `@main` |
| variável local | `%v.nome.N = alloca T` no bloco de entrada | registro de ativação na pilha; fileiras/fichas locais com mais de 65536 células vão para o heap (`malloc` no início, `free` antes de cada `ret`); o limite de 65536 células vale por variável, e o quadro inteiro da receita fica na pilha do executável (256 MB no macOS) |
| parâmetro básico | valor copiado para uma `alloca` | passagem por valor |
| parâmetro fileira/ficha | `ptr` | passagem por referência |
| receita | `define T @r.nome.N(...)` | com `exige`, recebe também a linha da chamada |
| programa principal | `define i32 @main()` | sentenças do nível do arquivo, em ordem |

## 2. Esquema de tradução

### Expressões (seções 6.4 e 6.5)
| Construção | Código gerado |
|---|---|
| expressão constante | o valor já calculado na compilação (`2 ^ 3 ^ 2` vira `512`) |
| `a + b`, `a - b`, `a * b` | `add/sub/mul i32`, ou `fadd/fsub/fmul double` se algum lado é real (o inteiro passa por `sitofp`) |
| `a / b` | `sitofp` dos lados inteiros, verificação de divisor zero, `fdiv double` |
| `a quociente b`, `a resto b` | verificação de divisor zero, `sdiv` / `srem i32`; divisor -1 é tratado à parte (`sub i32 0, a` / resto 0, com `select` quando o divisor não é constante), porque `sdiv` de -2147483648 por -1 é indefinido no LLVM (`_divisao_inteira`) |
| `a ^ b` | inteiros: rotina `@__qp_pot_i32` (exponenciação por quadrados: no máximo 31 voltas); real: `@llvm.pow.f64` |
| `-a` | `sub i32 0, a` ou `fneg double a` |
| `a < b` etc. | `icmp slt/sle/sgt/sge`, `fcmp olt/...` ou `strcmp` + `icmp` para textos |
| `a = b`, `a ~= b` | `icmp eq/ne`, `fcmp oeq/une` ou `strcmp` |
| `.nao. a` | `xor i1 a, true` |
| `a .e. b`, `a .ou. b` | curto-circuito com desvios: o resultado fica numa `alloca i1`; o lado direito só é avaliado se necessário (seção 6.6.2) |
| `v@i` | `@__qp_indice` (verifica `A ≤ i ≤ B`, devolve `i − A`) + `getelementptr [N x T], ptr v, i32 0, i32 deslocamento` (seção 6.4.3: base + deslocamento × largura) |
| `p:c` | `getelementptr %ficha.Nome.k, ptr p, i32 0, i32 k` (k = posição do campo) |
| `f[a, b]` | avaliação dos argumentos da esquerda para a direita e `call` (seção 6.9) |

### Sentenças (seção 6.6)
| Construção | Código gerado |
|---|---|
| `x é T vale e` | `alloca` no bloco de entrada; `store` do valor convertido (e verificado, se T tem faixa) |
| `x é T` | `store` do valor inicial (0, 0.0, "", falso ou o limite inferior da faixa); fileiras e fichas: `memset` com zero ou um laço que inicia cada elemento |
| `alvo recebe e` | avalia `e`, converte para o tipo do alvo e verifica a faixa; depois calcula o endereço do alvo (com `@__qp_indice` se houver `v@i`) e faz `store`. O lado direito é avaliado antes do alvo |
| `quando C << S1 >> contrario << S2 >>` | `br i1 C, label %entao, label %senao`; ao fim de cada ramo, `br label %fim_quando` (Fig. 6.36) |
| `durante C << S >>` | rótulos `durante.cond` → `durante.corpo` → volta a `durante.cond`; saída em `durante.fim` |
| `conte i em A até B pulando P << S >>` | `A` e `B` calculados uma vez; `conte.cond` faz o primeiro teste `i ≤ B` (ou `i ≥ B` se P < 0); `conte.prox` soma P em 64 bits e decide a próxima volta, assim o laço nunca dá a volta no limite do inteiro |
| `basta` | `br label` para o rótulo de saída do laço mais interno |
| `devolva e` | conversão, verificação de faixa e `ret` |
| `exige C` | no início da receita: `br i1 C` para o corpo ou para a rotina de erro, com a linha da chamada |

## 3. Ambiente de execução (`ambiente_execucao.py`)

As rotinas de apoio são escritas em LLVM IR e incluídas no programa **só quando usadas**
(`@__qp_...`). Elas chamam apenas a biblioteca C:

| Rotina | Função |
|---|---|
| `escreve_i32/f64/txt/log`, `nova_linha` | `mostre` e `exiba` (`printf`; real com 2 casas ou `com N casas`; lógico como verdade/mentira) |
| `pegue_i32/f64/txt` | leitura com `scanf`; fim da entrada devolve 0/0.0/""; entrada inválida é erro de execução |
| `acabou` | lê espaços com `getchar` e devolve o primeiro caractere útil com `ungetc` |
| `indice`, `faixa_i32/f64`, `divisor_i32/f64`, `raiz`, `pot_i32`, `erro_exige` | verificações; em caso de erro escrevem `Erro de execução na linha N: ...` na saída padrão e chamam `exit(1)` |
| `soma_de_*`, `media_de_*`, `maior_de_*`, ... | reduções sobre a fileira (laço com `phi`), geradas por tipo de elemento |

## 4. Exemplo

```
soma é real vale 0
conte i em 1 até 10 <<
    soma recebe soma + pegue_real[]
>>
mostre["Média: ", soma / 10]
```

```llvm
@g.soma.1 = global double zeroinitializer

define i32 @main() {
entrada:
  %v.i.2 = alloca i32
  %v.i_fim.3 = alloca i32
  store double 0x0000000000000000, ptr @g.soma.1
  store double 0x0000000000000000, ptr @g.soma.1
  store i32 1, ptr %v.i.2
  store i32 10, ptr %v.i_fim.3
  br label %conte.cond.4
conte.cond.4:
  %t8 = load i32, ptr %v.i.2
  %t9 = load i32, ptr %v.i_fim.3
  %t10 = icmp sle i32 %t8, %t9
  br i1 %t10, label %conte.corpo.5, label %conte.fim.7
conte.corpo.5:
  %t11 = load double, ptr @g.soma.1
  %t12 = call double @__qp_pegue_f64(i32 3)
  %t13 = fadd double %t11, %t12
  store double %t13, ptr @g.soma.1
  br label %conte.prox.6
conte.prox.6:
  %t14 = load i32, ptr %v.i.2
  %t15 = sext i32 %t14 to i64
  %t16 = add i64 %t15, 1
  %t17 = load i32, ptr %v.i_fim.3
  %t18 = sext i32 %t17 to i64
  %t19 = icmp sle i64 %t16, %t18
  %t20 = trunc i64 %t16 to i32
  store i32 %t20, ptr %v.i.2
  br i1 %t19, label %conte.corpo.5, label %conte.fim.7
conte.fim.7:
  %t21 = load double, ptr @g.soma.1
  %t22 = fdiv double %t21, 0x4024000000000000
  call void @__qp_escreve_txt(ptr @.txt.0)
  call void @__qp_escreve_f64(double %t22, i32 2)
  call void @__qp_nova_linha()
  ret i32 0
}
```

Depois do `@main` vêm as rotinas de apoio usadas (`@__qp_pegue_f64`, `@__qp_escreve_txt`, `@__qp_escreve_f64`, `@__qp_nova_linha`) e as declarações da biblioteca C.
