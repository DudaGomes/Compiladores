#!/bin/bash
# demo.sh: demonstração guiada da Etapa 2 (serve só para a apresentação;
# não faz parte do compilador nem dos testes).
#
# Uso (de qualquer pasta):
#   ./demo.sh                 passos 1 a 11, com pausa "Enter para continuar" entre eles
#   ./demo.sh 5               só o passo 5, sem pausa
#   ./demo.sh 5-              do passo 5 até o 11, com pausas
#   ./demo.sh 0               confere python3 e clang e lista os passos e os testes
#   ./demo.sh 12              extra: programa "pedido na hora" (só roda com o número)
#   ./demo.sh lista           lista os testes com nome
#   ./demo.sh erro-sintatico  roda o teste com esse nome (vários nomes: um depois do outro)
#   ./demo.sh exemplo exemplos/avancado/ok/05_recursao
#                             mostra e roda qualquer exemplo, como o testar.py faz
#
# Nos nomes, maiúsculas, acentos, '_' e espaço não importam:
# "Erro Sintático", "erro_sintatico" e "erro-sintatico" são o mesmo teste.
#
# Cada passo mostra o comando antes de executá-lo e, quando importa, o código
# de saída. Os programas curtos e os executáveis ficam numa pasta temporária
# (/tmp/quipo_demo_sh), apagada quando o script termina. Não rode duas
# demonstrações ao mesmo tempo; se acontecer, a segunda usa outra pasta.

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

uso() {
    echo "uso: ./demo.sh [N | N- ]            (N de 0 a 12)"
    echo "     ./demo.sh NOME [NOME...]         (./demo.sh lista mostra os nomes)"
    echo "     ./demo.sh exemplo CAMINHO [...]  (qualquer exemplo de exemplos/)"
    exit 2
}

prepara() {
    # se outra demonstração estiver rodando (por exemplo, parada numa pausa em
    # outra aba), usa uma pasta própria para não apagar a dela
    if [ -f "$D/.pid" ] && kill -0 "$(cat "$D/.pid" 2> /dev/null)" 2> /dev/null; then D="$D.$$"; fi
    rm -rf "$D" && mkdir -p "$D" || exit 2
    echo $$ > "$D/.pid"
    trap limpa EXIT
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
    case "$1" in
        [0-9]*) printf '\n---- Enter para continuar (próximo: D%s) ----' "$1" ;;
        *)      printf '\n---- Enter para continuar (próximo: %s) ----' "$1" ;;
    esac
    read -r _ || true
    echo
}

d0() {
    rodac "python3 --version"
    rodac "clang --version | head -1"
    echo
    echo "Passos:"
    for k in $(seq 1 12); do printf "  ./demo.sh %-3s %s\n" "$k" "${TITULOS[$k]}"; done
    echo
    lista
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

d_entrada() {
    local Q=exemplos/iniciante/ok/01_tipos_basicos.qpo
    rodac "./quipo $Q"
    dica "arquivo como argumento não é aceito: o fonte vem sempre da entrada padrão"
    rodac "./quipo -o $D/tipos < $Q > /dev/null"
    rodac "cat $Q | ./quipo -o $D/tipos > /dev/null"
    rodac "printf 'mostre[\"lido da entrada padrão\"]\\n' | ./quipo -o $D/digitado > /dev/null"
    rodac "$D/digitado"
    dica "< arquivo, cat | e printf |: os três chegam ao compilador pela entrada padrão"
}

d12() {
    roda  "cat -n $D/quadrados.qpo"
    rodac "./quipo -o $D/quadrados < $D/quadrados.qpo > /dev/null"
    rodac "$D/quadrados"
}

# ---------------------------------------------------------------- testes com nome
# Cada linha: nome|descrição|ação. A ação é um passo numerado (passo N), um
# exemplo da pasta exemplos/ (exemplo CAMINHO), uma função deste script
# (funcao NOME) ou um grupo (grupo NOME...).
CATALOGO=(
  "#Geral (itens b e c)"
  "ambiente|confere python3 e clang e lista os passos e os testes|passo 0"
  "ir|LLVM IR impressa: faixa, curto-circuito, exige e estouro (b, c.III)|passo 4"
  "saida-padrao|o erro de compilação sai na SAÍDA PADRÃO, com código 1 (c.II)|passo 5"
  "entrada-padrao|o fonte vem da ENTRADA PADRÃO, nunca de argumento (c.I)|funcao d_entrada"
  "erro-lexico|erros léxicos, vários de uma vez, cada um com a linha|passo 6"
  "erro-sintatico|erros sintáticos (para no primeiro), com a linha|passo 7"
  "erro-semantico|erro semântico: argumento texto em parâmetro inteiro|passo 8"
  "varios-erros|vários erros semânticos de uma vez, sem cascata|passo 9"
  "erro-execucao|erros de execução: exige, faixa e pilha esgotada|passo 10"
  "todos|python3 testar.py: os 128 exemplos (cerca de 30 s)|passo 11"
  "pedido|programa pedido na hora: quadrados de 1 a 10|passo 12"
  "#Iniciante (item d): declaração, operadores, entrada e saída, tipos"
  "iniciante|o nível inteiro: acerto e os quatro erros abaixo, em sequência|grupo iniciante-acerto iniciante-erro-lexico iniciante-erro-sintatico iniciante-erro-semantico iniciante-erro-execucao"
  "iniciante-acerto|todos os tipos e operadores, com entrada e saída|passo 1"
  "iniciante-erro-lexico|% no lugar de resto|exemplo exemplos/iniciante/erro/01_lexico_operador_porcento"
  "iniciante-erro-sintatico|comparação encadeada (a < b <= c)|exemplo exemplos/iniciante/erro/07_sintatico_comparacao_encadeada"
  "iniciante-erro-semantico|real guardado em inteiro|exemplo exemplos/iniciante/erro/09_semantico_tipo_incompativel"
  "iniciante-erro-execucao|divisão por zero (compila; para ao executar)|exemplo exemplos/iniciante/ok/11_erro_execucao_divisao"
  "iniciante-operadores|relacionais e lógicos, precedência e curto-circuito|exemplo exemplos/iniciante/ok/03_relacionais_e_logicos"
  "#Intermediário (item e): atribuição, condicional e repetição"
  "intermediario|o nível inteiro: acerto e os quatro erros abaixo, em sequência|grupo intermediario-acerto intermediario-erro-lexico intermediario-erro-sintatico intermediario-erro-semantico intermediario-erro-execucao"
  "intermediario-acerto|durante, quando, conte, conforme e basta|passo 2"
  "intermediario-erro-lexico|&& no lugar de .e.|exemplo exemplos/intermediario/erro/01_lexico_e_comercial"
  "intermediario-erro-sintatico|bloco << sem o >>|exemplo exemplos/intermediario/erro/03_sintatico_bloco_sem_fechar"
  "intermediario-erro-semantico|condição que não é lógica|exemplo exemplos/intermediario/erro/07_semantico_condicao_nao_logica"
  "intermediario-erro-execucao|índice fora da faixa da fileira|exemplo exemplos/intermediario/ok/11_erro_execucao_indice"
  "#Avançado (item f): receitas, tipos básicos e derivados, local e global"
  "avancado|o nível inteiro: acerto e os quatro erros abaixo, em sequência|grupo avancado-acerto avancado-erro-lexico avancado-erro-sintatico avancado-erro-semantico avancado-erro-execucao"
  "avancado-acerto|receitas com muda, contratos, fatia e conforme|passo 3"
  "avancado-erro-lexico|:= no lugar de recebe|exemplo exemplos/avancado/erro/23_lexico_atribuicao_de_pascal"
  "avancado-erro-sintatico|parâmetros entre parênteses|exemplo exemplos/avancado/erro/02_sintatico_parametros_entre_parenteses"
  "avancado-erro-semantico|escopo: receita usa global declarada depois dela|exemplo exemplos/avancado/erro/12_semantico_global_declarada_depois"
  "avancado-erro-execucao|exige não atendido na chamada|exemplo exemplos/avancado/ok/08_erro_execucao_exigencia"
  "avancado-escopo|globais, locais e constantes; local escondendo global|exemplo exemplos/avancado/ok/06_globais_e_locais"
)

# normaliza "Erro Sintático" -> erro-sintatico
normaliza() {
    # cada letra acentuada é trocada inteira (em locale C, [áé] casaria byte a byte);
    # também some o acento solto (letra + acento combinante) e o traço tipográfico
    # vira '-'; depois: minúsculas, '_' e espaço viram '-', traços repetidos ou
    # nas pontas saem
    printf '%s' "$1" | LC_ALL=C sed -e 's/á/a/g;s/à/a/g;s/â/a/g;s/ã/a/g;s/é/e/g;s/ê/e/g;s/í/i/g;s/ó/o/g;s/ô/o/g;s/õ/o/g;s/ú/u/g;s/ç/c/g;s/Á/a/g;s/À/a/g;s/Â/a/g;s/Ã/a/g;s/É/e/g;s/Ê/e/g;s/Í/i/g;s/Ó/o/g;s/Ô/o/g;s/Õ/o/g;s/Ú/u/g;s/Ç/c/g' \
        -e $'s/\xcc[\x80-\x83\xa7]//g' -e $'s/\xe2\x80[\x90-\x95]/-/g' \
        | tr 'A-Z_ ' 'a-z--' | tr -s '-' | sed -e 's/^-//' -e 's/-$//'
}

# apelidos curtos para os nomes do catálogo
apelido() {
    case "$1" in
        lexico|lexica)     echo erro-lexico ;;
        sintatico|sintaxe|sintatica|erro-sintaxe) echo erro-sintatico ;;
        semantico|semantica) echo erro-semantico ;;
        execucao)          echo erro-execucao ;;
        ok|correto|certo|sucesso) echo acerto ;;
        escopo)            echo avancado-escopo ;;
        operadores)        echo iniciante-operadores ;;
        entrada)           echo entrada-padrao ;;
        traducao|llvm)     echo ir ;;
        testar|testes)     echo todos ;;
        *)                 echo "$1" ;;
    esac
}

# nome digitado -> nome do catálogo (devolve 1 se não acha)
resolve() {
    local n niv resto
    n=$(normaliza "$1"); n=${n//-de-/-}
    n=$(apelido "$n")
    if procura "$n" > /dev/null; then echo "$n"; return 0; fi
    case "$n" in
        iniciante-*|intermediario-*|avancado-*)
            niv=${n%%-*}; resto=$(apelido "${n#*-}")
            procura "$niv-$resto" > /dev/null && { echo "$niv-$resto"; return 0; } ;;
    esac
    return 1
}

# acha "nome|descrição|ação" no catálogo; devolve 1 se não existe
procura() {
    local linha
    for linha in "${CATALOGO[@]}"; do
        [ "${linha%%|*}" = "$1" ] && { echo "$linha"; return 0; }
    done
    return 1
}

# só os nomes do catálogo, um por linha
nomes() {
    local linha
    for linha in "${CATALOGO[@]}"; do
        [ "${linha#\#}" = "$linha" ] && echo "${linha%%|*}"
    done
}

lista() {
    local linha nome resto desc
    echo "Testes com nome (./demo.sh NOME; vários nomes rodam em sequência):"
    for linha in "${CATALOGO[@]}"; do
        case "$linha" in
            \#*) printf '\n  %s\n' "${linha#\#}" ;;
            *)   nome=${linha%%|*}; resto=${linha#*|}; desc=${resto%%|*}
                 printf "    %-30s %s\n" "$nome" "$desc" ;;
        esac
    done
    echo
    echo "  Qualquer exemplo: ./demo.sh exemplo exemplos/<nível>/<ok|erro>/<nome>"
    echo "  Só um nível no testar.py: python3 testar.py iniciante (ou intermediario, avancado, especificacao)"
}

# exemplo CAMINHO: mostra o fonte e roda como o testar.py roda
# (erro/: compila e mostra a mensagem; ok/: compila e executa com o .in, se houver)
exemplo() {
    local Q=${1%.qpo} nome
    if [ ! -f "$Q.qpo" ]; then echo "não achei o exemplo $Q.qpo"; return 2; fi
    nome=$(basename "$Q")
    roda "cat -n $Q.qpo"
    case "$Q" in
        */erro/*)
            rodac "./quipo < $Q.qpo" ;;
        *)
            rodac "./quipo -o $D/$nome < $Q.qpo > /dev/null"
            if [ -f "$Q.in" ]; then
                roda "cat $Q.in"
                rodac "$D/$nome < $Q.in"
            else
                rodac "$D/$nome"
            fi ;;
    esac
    [ -f "$Q.esperado" ] && dica "saída esperada (o testar.py confere): $(tr '\n' ' ' < "$Q.esperado" | cut -c1-150)"
}

# executa um teste com nome (já normalizado)
teste() {
    local linha nome desc acao
    linha=$(procura "$1") || return 2
    nome=${linha%%|*}; linha=${linha#*|}; desc=${linha%%|*}; acao=${linha#*|}
    case "$acao" in
        grupo\ *)
            local itens=(${acao#grupo }) k
            for ((k = 0; k < ${#itens[@]}; k++)); do
                teste "${itens[$k]}"
                [ $((k + 1)) -lt ${#itens[@]} ] && pausa "${itens[$((k + 1))]}"
            done ;;
        passo\ *)
            printf '\n%s [%s] = passo %s: %s %s\n' "$I" "$nome" "${acao#passo }" "$desc" "$R"
            "d${acao#passo }" ;;
        exemplo\ *)
            printf '\n%s [%s] %s %s\n' "$I" "$nome" "$desc" "$R"
            exemplo "${acao#exemplo }" ;;
        funcao\ *)
            printf '\n%s [%s] %s %s\n' "$I" "$nome" "$desc" "$R"
            "${acao#funcao }" ;;
    esac
}

passo() { cabecalho "$1"; "d$1"; }

# ./demo.sh exemplo CAMINHO...: confere todos antes de rodar qualquer um
modo_exemplo() {
    local q k=0
    [ $# -ge 1 ] || uso
    for q in "$@"; do
        [ -f "${q%.qpo}.qpo" ] || { echo "não achei o exemplo ${q%.qpo}.qpo"; exit 2; }
    done
    prepara
    for q in "$@"; do
        [ $k -gt 0 ] && pausa "${q%.qpo}"
        printf '\n%s [exemplo] %s %s\n' "$I" "${q%.qpo}" "$R"
        exemplo "$q"
        k=$((k + 1))
    done
    printf '\nFim da demonstração.\n'
    exit 0
}

# ./demo.sh NOME...: confere todos antes de rodar qualquer um
modo_nomes() {
    local a n parecidos k junto
    NOMES=()
    # nomes digitados sem aspas (./demo.sh erro sintatico) viram um nome só
    if [ $# -gt 1 ] && junto=$(resolve "$*"); then
        for a in "$@"; do resolve "$a" > /dev/null || { set -- "$*"; break; }; done
    fi
    for a in "$@"; do
        if ! n=$(resolve "$a"); then
            echo "não conheço o teste '$a'."
            n=$(normaliza "$a")
            [ -n "$n" ] && parecidos=$(nomes | grep -F -- "${n#erro-}" | tr '\n' ' ')
            [ -n "$parecidos" ] && echo "parecidos: $parecidos"
            echo "./demo.sh lista mostra todos os nomes."
            exit 2
        fi
        NOMES+=("$n")
    done
    prepara
    for ((k = 0; k < ${#NOMES[@]}; k++)); do
        teste "${NOMES[$k]}"
        [ $((k + 1)) -lt ${#NOMES[@]} ] && pausa "${NOMES[$((k + 1))]}"
    done
    printf '\nFim da demonstração.\n'
    exit 0
}

if [ $# -eq 0 ]; then
    INICIO=1; FIM=$ULTIMO
else
    case "$1" in
        [0-9]|1[0-2])         INICIO=$1; FIM=$1; SEM_PAUSA=1 ;;
        [1-9]-|1[01]-)        INICIO=${1%-}; FIM=$ULTIMO ;;
        ""|*[0-9]*)           uso ;;
        *)
            case "$(normaliza "$1")" in
                lista|ajuda|h|help)   lista; exit 0 ;;
                exemplo|exemplos)     shift; modo_exemplo "$@" ;;
                *)                    modo_nomes "$@" ;;
            esac ;;
    esac
    [ $# -le 1 ] || uso
fi

prepara
for ((k = INICIO; k <= FIM; k++)); do
    passo "$k"
    [ "$k" -lt "$FIM" ] && pausa $((k + 1))
done
printf '\nFim da demonstração.\n'
