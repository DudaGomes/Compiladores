#!/bin/bash
# demo.sh: demonstração guiada da Etapa 2 (serve só para a apresentação;
# não faz parte do compilador nem dos testes).
#
# Uso (de qualquer pasta):
#   ./demo.sh        passos 1 a 11, com pausa "Enter para continuar" entre eles
#   ./demo.sh 5      só o passo 5, sem pausa
#   ./demo.sh 5-     do passo 5 até o 11, com pausas
#   ./demo.sh 0      confere python3 e clang e lista os passos
#   ./demo.sh 12     extra: programa "pedido na hora" (só roda com o número)
#
# Cada passo mostra o comando antes de executá-lo e, quando importa, o código
# de saída. Os programas curtos e os executáveis ficam numa pasta temporária
# (/tmp/quipo_demo_sh), apagada quando o script termina.

cd "$(dirname "$0")" || exit 2
D="${QUIPO_DEMO_BASE:-/tmp}/quipo_demo_sh"
ULTIMO=11        # o passo 12 é extra

if [ -t 1 ]; then N=$(printf '\033[1m'); I=$(printf '\033[7m'); R=$(printf '\033[0m'); else N=; I=; R=; fi

TITULOS=(
  "Conferência do ambiente e lista de passos"
  "Iniciante, correto: todos os tipos e operadores, com entrada e saída (item d)"
  "Intermediário, correto: durante, quando, conte, conforme e basta (item e)"
  "Avançado, correto: receitas com muda, contratos, fatia e conforme (item f)"
  "LLVM IR impressa pelo compilador: faixa, curto-circuito, exige, estouro (itens b e c.III)"
  "O erro de compilação vai para a SAÍDA PADRÃO, com código 1 (item c.II)"
  "Erros léxicos (item d)"
  "Erros sintáticos (item e)"
  "Erro semântico (item f)"
  "Vários erros semânticos de uma vez, sem cascata (item f)"
  "Erros de execução: exige, faixa e pilha esgotada (item f)"
  "Todos os exemplos: python3 testar.py (fechamento e ponto extra)"
  "Extra: programa pedido na hora (quadrados de 1 a 10)"
)

uso() { echo "uso: ./demo.sh [N | N- ]   (N de 0 a 12)"; exit 2; }

prepara() {
    rm -rf "$D" && mkdir -p "$D" || exit 2
    cat > "$D/mini.qpo" <<'FIM'
tipo Mes é inteiro 1 até 12
m é Mes vale pegue_inteiro[]
receita dobro usa n é inteiro dá inteiro exige n >= 0 <<
    devolva n * 2
>>
quando m > 6 .e. dobro[m] < 20 << mostre["segundo semestre"] >>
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
    cat > "$D/recursao.qpo" <<'FIM'
receita f usa n é inteiro dá inteiro <<
    devolva f[n + 1] + 1
>>
mostre["antes"]
mostre[f[1]]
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
    rodac "python3 --version"
    rodac "clang --version | head -1"
    echo
    echo "Passos:"
    for k in $(seq 1 12); do printf "  ./demo.sh %-3s %s\n" "$k" "${TITULOS[$k]}"; done
}

d1() {
    local Q=exemplos/iniciante/ok/08_todos_os_tipos_e_operadores
    roda  "cat -n $Q.qpo"
    rodac "./quipo -o $D/tipos < $Q.qpo > /dev/null"
    roda  "cat $Q.in"
    rodac "$D/tipos < $Q.in"
    dica "compilou com código 0; o executável leu a entrada padrão (pegue_texto, pegue_inteiro, pegue_real)"
    dica "linhas 13-19: tipo com faixa, fileira e ficha; linhas 27-35: todos os operadores"
}

d2() {
    local Q=exemplos/intermediario/ok/08_leitura_conforme_e_basta
    roda  "cat -n $Q.qpo"
    rodac "./quipo -o $D/inter < $Q.qpo > /dev/null"
    roda  "cat $Q.in"
    rodac "$D/inter < $Q.in"
    dica "linha 7: durante até a entrada acabar; 28: conte para trás; 33 e 44: conforme; 54: basta quando"
    dica "o conforme da linha 44 não tem contrario: o compilador conferiu que os ramos cobrem 1 até 12"
}

d3() {
    local Q=exemplos/avancado/ok/10_turma_muda_contratos_e_fatia
    roda  "cat -n $Q.qpo"
    rodac "./quipo -o $D/turma < $Q.qpo > /dev/null"
    roda  "cat $Q.in"
    rodac "$D/turma < $Q.in"
    dica "linha 13: exige e garante; 29: muda (ordena altera a fileira de quem chamou); 48: muda com inteiros"
    dica "linha 70: fatia turma@(1 até 2) passada a um parâmetro 'fileira de Aluno' (sem cópia)"
    Q=exemplos/avancado/ok/13_textos_conforme_e_garante
    roda  "cat -n $Q.qpo"
    rodac "./quipo -o $D/conceito < $Q.qpo > /dev/null"
    rodac "$D/conceito < $Q.in"
    dica "linhas 4-9: conforme sem contrario sobre o tipo Nota (0 até 10): os ramos cobrem a faixa inteira"
}

d4() {
    roda  "cat -n $D/mini.qpo"
    roda  "./quipo -o $D/mini < $D/mini.qpo | head -71"
    roda  "ls $D/mini*"
    rodac "echo 7 | $D/mini"
    rodac "echo 13 | $D/mini"
    dica "qp_confere_inteiro(..., i32 1, i32 12, ...\"Mes\"..., i32 2): a faixa do tipo, conferida na linha 2"
    dica "e.dir / e.fim / phi: curto-circuito do .e. (dobro[m] só é chamada se m > 6)"
    dica "qr_dobro(..., i32 6): a linha da chamada vai junto, para a mensagem do exige"
    dica "llvm.smul.with.overflow: n * 2 com detecção de estouro; as funções qp_ estão em ambiente_execucao.c"
}

d5() {
    local Q=exemplos/iniciante/erro/05_sintatico_atribuicao_com_igual.qpo
    rodac "./quipo -o $D/prog < $Q 2> /dev/null"
    rodac "./quipo -o $D/prog < $Q > /dev/null"
    roda  "ls $D"
    dica "com 2> /dev/null a mensagem aparece; com > /dev/null ela some: foi para a saída padrão"
    dica "código 1 e nenhum arquivo prog nem prog.ll: com erro, nada é gerado"
}

d6() {
    local Q=exemplos/intermediario/erro/01_lexico_e_comercial
    roda  "cat -n $Q.qpo"
    rodac "./quipo < $Q.qpo"
    rodac "printf 'a é inteiro vale 5 %% 2\\nquando a == 1 << mostre[a] >>\\n' | ./quipo"
    rodac "printf 'x é real vale 1e-6\\n' | ./quipo"
    dica "todos os erros léxicos são listados, cada um com a linha e a forma certa na Quipo"
}

d7() {
    local Q=exemplos/intermediario/erro/03_sintatico_bloco_sem_fechar
    roda  "cat -n $Q.qpo"
    rodac "./quipo < $Q.qpo"
    dica "a mensagem diz em que linha o << foi aberto"
    rodac "./quipo < exemplos/intermediario/erro/16_sintatico_if_de_outra_linguagem.qpo"
    rodac "printf 'x é inteiro vale 1\\nx = 5\\n' | ./quipo"
    dica "a análise sintática para no primeiro erro"
}

d8() {
    local Q=exemplos/avancado/erro/07_semantico_tipo_de_argumento
    roda  "cat -n $Q.qpo"
    rodac "./quipo < $Q.qpo"
}

d9() {
    roda  "cat -n $D/varios.qpo"
    rodac "./quipo < $D/varios.qpo"
    roda  "cat -n $D/cascata.qpo"
    rodac "./quipo < $D/cascata.qpo"
    dica "cascata: as linhas 2 e 3 usam 'a', mas só a linha 1 tem erro (o tipo interno ERRO não gera mensagem nova)"
    local Q=exemplos/avancado/erro/22_semantico_varios_erros
    roda  "cat -n $Q.qpo"
    rodac "./quipo < $Q.qpo"
}

d10() {
    local Q=exemplos/avancado/ok/08_erro_execucao_exigencia
    rodac "./quipo -o $D/raiz < $Q.qpo > /dev/null"
    rodac "$D/raiz < $Q.in"
    dica "a mensagem do exige aponta a linha da CHAMADA (13)"
    Q=exemplos/avancado/ok/09_erro_execucao_faixa
    rodac "./quipo -o $D/faixa < $Q.qpo > /dev/null"
    rodac "$D/faixa"
    rodac "$D/faixa 2> /dev/null"
    dica "o erro de execução vai para a saída de erro (com 2> /dev/null some), como manda a especificação"
    roda  "cat -n $D/recursao.qpo"
    rodac "./quipo -o $D/recursao < $D/recursao.qpo > /dev/null"
    rodac "$D/recursao"
    dica "recursão sem fim: qp_confere_pilha para o programa com a mensagem, sem falha de segmentação"
}

d11() {
    dica "leva cerca de 30 s; enquanto roda, explicar o que ele confere"
    roda  "python3 testar.py"
}

d12() {
    roda  "cat -n $D/quadrados.qpo"
    rodac "./quipo -o $D/quadrados < $D/quadrados.qpo > /dev/null"
    rodac "$D/quadrados"
}

passo() { cabecalho "$1"; "d$1"; }

case "$1" in
    "")                       INICIO=1; FIM=$ULTIMO ;;
    [0-9]|1[0-2])             INICIO=$1; FIM=$1; SEM_PAUSA=1 ;;
    [1-9]-|1[01]-)            INICIO=${1%-}; FIM=$ULTIMO ;;
    *)                        uso ;;
esac
[ $# -le 1 ] || uso

prepara
for ((k = INICIO; k <= FIM; k++)); do
    passo "$k"
    [ "$k" -lt "$FIM" ] && pausa $((k + 1))
done
printf '\nFim da demonstração.\n'
