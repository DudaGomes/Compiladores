#!/bin/bash
# demo.sh: demonstração guiada da Etapa 2 (serve só para a apresentação;
# não faz parte do compilador nem dos testes).
#
# Uso (de qualquer pasta):
#   ./demo.sh        passos 1 a 12, com pausa "Enter para continuar" entre eles
#   ./demo.sh 5      só o passo 5, sem pausa
#   ./demo.sh 5-     do passo 5 até o 12, com pausas
#   ./demo.sh 0      confere python3 e clang e lista os passos
#   ./demo.sh 13     extra: programa "pedido na hora" (só roda com o número)
#
# Os programas curtos e os executáveis ficam numa pasta temporária
# (/tmp/quipo_demo_sh), apagada quando o script termina.

cd "$(dirname "$0")" || exit 2
D="${QUIPO_DEMO_BASE:-/tmp}/quipo_demo_sh"
ULTIMO=12        # o passo 13 é extra

if [ -t 1 ]; then N=$(printf '\033[1m'); I=$(printf '\033[7m'); R=$(printf '\033[0m'); else N=; I=; R=; fi

TITULOS=(
  "Conferência do ambiente e lista de passos"
  "Iniciante, correto: fileiras e reduções, com entrada e saída (item d)"
  "Intermediário, correto: quando encadeado dentro de conte (item e)"
  "Avançado, correto: fileira e ficha passadas por referência (item f)"
  "LLVM IR impressa pelo compilador para um programa pequeno (itens b e c.III)"
  "Curto-circuito do .e. na IR (item b, opcional)"
  "O erro vai para a SAÍDA PADRÃO (item c.II)"
  "Erro léxico (item d)"
  "Erro sintático (item e)"
  "Erro semântico (item f)"
  "Vários erros semânticos de uma vez, sem cascata (item f)"
  "Erros de execução: exige e tipo com faixa (item f)"
  "Todos os exemplos: python3 testar.py (fechamento)"
  "Extra: programa pedido na hora (quadrados de 1 a 10)"
)

uso() { echo "uso: ./demo.sh [N | N- ]   (N de 0 a 13)"; exit 2; }

prepara() {
    rm -rf "$D" && mkdir -p "$D" || exit 2
    cat > "$D/media.qpo" <<'FIM'
soma é real vale 0
conte i em 1 até 10 <<
    soma recebe soma + pegue_real[]
>>
mostre["Média: ", soma / 10]
FIM
    cat > "$D/curto.qpo" <<'FIM'
x é inteiro vale 5
quando x > 0 .e. x < 10 << mostre["entre 1 e 9"] >>
FIM
    cat > "$D/varios.qpo" <<'FIM'
v é fileira 1 até 3 de real
v@4 recebe 1.0
quando 3 << mostre[1] >>
FIM
    cat > "$D/cascata.qpo" <<'FIM'
a é inteiro vale "x" + 1
b é inteiro vale a * 2
mostre[(a + 1) * b]
FIM
    cat > "$D/quadrados.qpo" <<'FIM'
v é fileira 1 até 10 de inteiro
conte i em 1 até 10 <<
    v@i recebe i * i
>>
conte i em 1 até 10 <<
    exiba[v@i, " "]
>>
mostre[]
mostre["Soma: ", soma_de[v], "  Média: ", media_de[v]]
FIM
}
limpa() { rm -rf "$D"; }
trap limpa EXIT
trap 'echo; exit 130' INT TERM

# roda "comando": mostra o comando como seria digitado e executa
roda()  { printf '\n%s$ %s%s\n' "$N" "$1" "$R"; eval "$1" < /dev/null; }
# rodac "comando": igual, e mostra o código de saída
rodac() { printf '\n%s$ %s%s\n' "$N" "$1" "$R"; eval "$1" < /dev/null; echo "código: $?"; }
# dica "texto": o que apontar na tela
dica()  { printf '\n  >> %s\n' "$1"; }

cabecalho() { printf '\n%s D%s. %s %s\n' "$I" "$1" "${TITULOS[$1]}" "$R"; }

pausa() {
    [ -n "$SEM_PAUSA" ] && return
    printf '\n---- Enter para continuar (próximo: D%s) ----' "$1"
    read -r _ || true
    echo
}

d0() {
    cabecalho 0
    rodac "python3 --version"
    rodac "clang --version | head -1"
    echo
    echo "Passos:"
    for k in $(seq 1 13); do printf "  ./demo.sh %-3s %s\n" "$k" "${TITULOS[$k]}"; done
}

d1() {
    roda  "cat exemplos/iniciante/ok/04_fileiras_e_reducoes.qpo"
    rodac "./quipo -o $D/vendas < exemplos/iniciante/ok/04_fileiras_e_reducoes.qpo > /dev/null"
    roda  "cat exemplos/iniciante/ok/04_fileiras_e_reducoes.in"
    rodac "$D/vendas < exemplos/iniciante/ok/04_fileiras_e_reducoes.in"
    dica "compilou com código 0; o executável leu a entrada padrão e imprimiu os resultados"
}

d2() {
    roda  "cat exemplos/intermediario/ok/02_situacao_alunos.qpo"
    rodac "./quipo -o $D/alunos < exemplos/intermediario/ok/02_situacao_alunos.qpo > /dev/null"
    rodac "$D/alunos < exemplos/intermediario/ok/02_situacao_alunos.in"
}

d3() {
    roda  "cat exemplos/avancado/ok/03_fileira_e_ficha_por_referencia.qpo"
    rodac "./quipo -o $D/resumo < exemplos/avancado/ok/03_fileira_e_ficha_por_referencia.qpo > /dev/null"
    rodac "$D/resumo < exemplos/avancado/ok/03_fileira_e_ficha_por_referencia.in"
    roda  "grep -n 'type {\\|^define' $D/resumo.ll | grep -v __qp_"
    dica "@r.le_valores.1(ptr %a.0.v): a fileira chega como ponteiro (por referência)"
}

d4() {
    roda  "cat $D/media.qpo"
    roda  "./quipo -o $D/media < $D/media.qpo | head -45"
    roda  "echo 1 2 3 4 5 6 7 8 9 10 | $D/media"
    roda  "ls $D/media*"
    dica "@g.soma.1 = global (estática); %v.i.2 = alloca (pilha); rótulos conte.cond/corpo/prox/fim"
    dica "a IR completa também fica gravada em media.ll"
}

d5() {
    roda  "cat $D/curto.qpo"
    roda  "./quipo -o $D/curto < $D/curto.qpo | sed -n '/define i32 @main/,/^}/p'"
    dica "br i1 ... label %logico.prox, label %logico.fim: se x > 0 for falso, não calcula x < 10"
}

d6() {
    rodac "./quipo < exemplos/iniciante/erro/05_sintatico_atribuicao_com_igual.qpo 2> /dev/null"
    rodac "./quipo < exemplos/iniciante/erro/05_sintatico_atribuicao_com_igual.qpo > /dev/null"
    dica "com 2> /dev/null a mensagem aparece; com > /dev/null ela some: foi para a saída padrão"
}

d7() {
    roda  "cat -n exemplos/iniciante/erro/04_lexico_igual_duplo.qpo"
    rodac "./quipo < exemplos/iniciante/erro/04_lexico_igual_duplo.qpo"
}

d8() {
    roda  "cat -n exemplos/intermediario/erro/03_sintatico_bloco_sem_fechar.qpo"
    rodac "./quipo < exemplos/intermediario/erro/03_sintatico_bloco_sem_fechar.qpo"
    dica "a mensagem diz em que linha o << foi aberto"
}

d9() {
    roda  "cat -n exemplos/avancado/erro/07_semantico_tipo_de_argumento.qpo"
    rodac "./quipo < exemplos/avancado/erro/07_semantico_tipo_de_argumento.qpo"
}

d10() {
    roda  "cat -n $D/varios.qpo"
    rodac "./quipo < $D/varios.qpo"
    roda  "cat -n $D/cascata.qpo"
    rodac "./quipo < $D/cascata.qpo"
    dica "cascata: as linhas 2 e 3 usam 'a', mas só a linha 1 tem erro (tipo interno 'erro')"
}

d11() {
    rodac "./quipo -o $D/raiz < exemplos/avancado/ok/08_erro_execucao_exigencia.qpo > /dev/null"
    rodac "$D/raiz < exemplos/avancado/ok/08_erro_execucao_exigencia.in"
    rodac "./quipo -o $D/faixa < exemplos/avancado/ok/09_erro_execucao_faixa.qpo > /dev/null"
    rodac "$D/faixa"
    dica "compilam com código 0; o executável para com código 1 e mostra a linha do erro"
}

d12() {
    dica "leva de 15 a 20 s no disco interno (de 40 s a quase 2 min no HD externo); enquanto roda, explicar o que ele confere"
    roda  "python3 testar.py"
}

d13() {
    roda  "cat $D/quadrados.qpo"
    rodac "./quipo -o $D/quadrados < $D/quadrados.qpo > /dev/null"
    rodac "$D/quadrados"
}

passo() { cabecalho "$1"; "d$1"; }

case "$1" in
    "")                       INICIO=1; FIM=$ULTIMO ;;
    [0-9]|1[0-3])             INICIO=$1; FIM=$1; SEM_PAUSA=1 ;;
    [1-9]-|1[0-2]-)           INICIO=${1%-}; FIM=$ULTIMO ;;
    *)                        uso ;;
esac
[ $# -le 1 ] || uso

prepara
if [ "$INICIO" = 0 ]; then d0; exit 0; fi
for ((k = INICIO; k <= FIM; k++)); do
    passo "$k"
    [ "$k" -lt "$FIM" ] && pausa $((k + 1))
done
printf '\nFim da demonstração.\n'
