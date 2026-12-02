#!/bin/sh
# Confere os programas que a LLM gerou na etapa 3.
# Uso (de qualquer pasta):  sh aplicacao/ensaio/conferir.sh  [media10|maior20|fibonacci15 ...]
# Para cada algoritmo cujo .qpo já foi colado em aplicacao/ensaio/, compila com o nosso
# compilador, executa com o .in (e o _extra.in) e compara a saída com o .esperado.
# Para conferir os .qpo de outra pasta (ex.: as soluções de controle):
#   FONTES=aplicacao/ensaio/referencia sh aplicacao/ensaio/conferir.sh
# Executáveis, .ll e saídas ficam numa pasta temporária apagada no fim: nada é gravado
# dentro de compilador/ nem de aplicacao/.

ENSAIO="$(cd "$(dirname "$0")" && pwd)"
COMP="$ENSAIO/../../compilador"
if [ -n "$FONTES" ]; then
    FONTES="$(cd "$FONTES" && pwd)" || exit 2
else
    FONTES="$ENSAIO"
fi
cd "$COMP" || exit 2
TMP="$(mktemp -d)" || exit 2
trap 'rm -rf "$TMP"' EXIT

[ $# -eq 0 ] && set -- media10 maior20 fibonacci15
falhas=0
faltando=0
for alg in "$@"; do
    fonte="$FONTES/$alg.qpo"
    echo "=== $alg ==="
    if [ ! -f "$fonte" ]; then
        echo "  (sem $alg.qpo ainda: cole o código da LLM em aplicacao/ensaio/$alg.qpo)"
        faltando=$((faltando + 1))
        continue
    fi
    if ! ./quipo -o "$TMP/$alg" < "$fonte" > "$TMP/$alg.compilacao.txt"; then
        echo "  ERRO DE COMPILAÇÃO (mensagem para o prompt de correção C):"
        sed 's/^/    /' "$TMP/$alg.compilacao.txt"
        falhas=$((falhas + 1))
        continue
    fi
    echo "  compilou (código de saída 0)"
    for entrada in "$ENSAIO/$alg.in" "$ENSAIO/${alg}_extra.in"; do
        [ -f "$entrada" ] || continue
        nome="$(basename "$entrada" .in)"
        # a saída de erro entra junto: um "Erro de execução ..." aparece na diferença (prompt D)
        "$TMP/$alg" < "$entrada" > "$TMP/$nome.obtido" 2>&1
        if diff -u "$ENSAIO/$nome.esperado" "$TMP/$nome.obtido" > /dev/null; then
            echo "  $nome: OK"
        else
            echo "  $nome: SAÍDA DIFERENTE (para o prompt de correção D)"
            diff -u "$ENSAIO/$nome.esperado" "$TMP/$nome.obtido" | sed 's/^/    /'
            falhas=$((falhas + 1))
        fi
    done
done
echo "falhas: $falhas   sem código ainda: $faltando"
[ "$falhas" -eq 0 ] && [ "$faltando" -eq 0 ]
