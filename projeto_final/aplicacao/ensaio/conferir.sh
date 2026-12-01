#!/bin/sh
# Confere os programas que a LLM gerou na etapa 3.
# Uso (de qualquer pasta):  sh aplicacao/ensaio/conferir.sh  [media10|maior20|fibonacci15 ...]
# Para cada algoritmo cujo .qpo já foi colado em aplicacao/ensaio/, compila com o nosso
# compilador (executável fica em compilador/) e compara a saída com os .esperado.

ENSAIO="$(cd "$(dirname "$0")" && pwd)"
COMP="$ENSAIO/../../compilador"
cd "$COMP" || exit 2

[ $# -eq 0 ] && set -- media10 maior20 fibonacci15
falhas=0
for alg in "$@"; do
    fonte="$ENSAIO/$alg.qpo"
    echo "=== $alg ==="
    if [ ! -f "$fonte" ]; then
        echo "  (sem $alg.qpo ainda: cole o código da LLM em aplicacao/ensaio/$alg.qpo)"
        continue
    fi
    echo "  \$ cd compilador && ./quipo -o $alg < ../aplicacao/ensaio/$alg.qpo"
    if ! ./quipo -o "$alg" < "$fonte" > "$ENSAIO/$alg.compilacao.txt"; then
        echo "  ERRO DE COMPILAÇÃO (mensagem para o prompt de correção):"
        sed 's/^/    /' "$ENSAIO/$alg.compilacao.txt"
        falhas=$((falhas + 1))
        continue
    fi
    echo "  compilou (IR em compilador/$alg.ll)"
    for entrada in "$ENSAIO/$alg.in" "$ENSAIO/${alg}_extra.in"; do
        [ -f "$entrada" ] || continue
        nome="$(basename "$entrada" .in)"
        "./$alg" < "$entrada" > "$ENSAIO/$nome.obtido"
        if diff -u "$ENSAIO/$nome.esperado" "$ENSAIO/$nome.obtido" > /dev/null; then
            echo "  $nome: OK"
        else
            echo "  $nome: SAÍDA DIFERENTE"
            diff -u "$ENSAIO/$nome.esperado" "$ENSAIO/$nome.obtido" | sed 's/^/    /'
            falhas=$((falhas + 1))
        fi
    done
done
echo "falhas: $falhas"
[ "$falhas" -eq 0 ]
