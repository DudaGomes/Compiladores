"""FASE 2: análise sintática.

A gramática está em gramatica/QuipoParser.g4; o ANTLR gera o parser
(gerado/QuipoParser.py), que monta a árvore sintática. A análise para no
primeiro erro sintático, e a mensagem procura dizer como corrigi-lo.
"""
from antlr4.error.ErrorListener import ErrorListener
from gerado.QuipoLexer import QuipoLexer as L
from gerado.QuipoParser import QuipoParser

from erros import ErroCompilacao

# Palavras de outras linguagens e a palavra da Quipo que as substitui.
ESTRANGEIRAS = {
    'if': 'quando', 'se': 'quando', 'else': 'contrario', 'senao': 'contrario',
    'senão': 'contrario', 'elif': 'contrario quando', 'while': 'durante',
    'enquanto': 'durante', 'for': 'conte', 'para': 'conte', 'return': 'devolva',
    'retorne': 'devolva', 'break': 'basta', 'def': 'receita', 'function': 'receita',
    'print': 'mostre[...]', 'escreva': 'mostre[...]', 'leia': 'pegue_inteiro[]',
    'input': 'pegue_texto[]', 'true': 'verdade', 'false': 'mentira',
    'verdadeiro': 'verdade', 'falso': 'mentira', 'int': 'inteiro', 'float': 'real',
    'string': 'texto', 'bool': 'logico', 'var': 'nome é TIPO',
}

# Operadores lógicos escritos por extenso.
LOGICOS_POR_EXTENSO = {'e': '.e.', 'ou': '.ou.', 'nao': '.nao.', 'não': '.nao.',
                       'and': '.e.', 'or': '.ou.', 'not': '.nao.'}

COMPARACOES = {L.MENOR, L.MENORIG, L.MAIOR, L.MAIORIG, L.IGUAL, L.DIF}

# Tokens com que uma expressão (ou uma sentença simples) pode terminar.
FIM_DE_EXPRESSAO = {L.INT_LIT, L.REAL_LIT, L.TEXTO_LIT, L.VERDADE, L.MENTIRA,
                    L.ID, L.FPAR, L.FCOL}


def analisar(fluxo):
    """Devolve a árvore sintática (regra 'programa') ou lança ErroCompilacao."""
    parser = QuipoParser(fluxo)
    parser.removeErrorListeners()
    parser.addErrorListener(_Ouvinte())
    return parser.programa()


class _Ouvinte(ErrorListener):
    """Recebe o primeiro erro do parser do ANTLR e o transforma em mensagem."""

    def syntaxError(self, recognizer, tok, line, column, msg, e):
        if tok is None or tok.type == -1:
            line, texto = _fim_inesperado(recognizer.getTokenStream())
        else:
            texto = _explicar(recognizer, tok)
        raise ErroCompilacao([f"Erro sintático na linha {line}: {texto}"])


def _fim_inesperado(fluxo):
    """O programa acabou no meio de algo: aponta a última linha útil e o '<<' aberto."""
    abertos, ultima = [], 1
    for t in fluxo.tokens:
        if t.type == L.ABRE:
            abertos.append(t.line)
        elif t.type == L.FECHA and abertos:
            abertos.pop()
        if t.type not in (L.NL, -1):
            ultima = t.line
    if abertos:
        return ultima, (f"fim do programa inesperado: o bloco aberto com '<<' na linha "
                        f"{abertos[-1]} não foi fechado com '>>'")
    return ultima, "fim do programa inesperado: a sentença está incompleta"


def _explicar(parser, tok):
    """Mensagem para o token inesperado 'tok'. Os casos são testados em ordem."""
    fluxo = parser.getTokenStream()
    anterior = fluxo.get(tok.tokenIndex - 1) if tok.tokenIndex > 0 else None
    seguinte = fluxo.get(tok.tokenIndex + 1) if tok.tokenIndex + 1 < len(fluxo.tokens) else None
    texto = tok.text

    # declarações que só podem existir no nível do arquivo
    if tok.type in (L.RECEITA, L.FICHA, L.TIPO) and _dentro_de_bloco(fluxo, tok):
        return f"'{texto}' só pode ser declarada no nível do arquivo, fora de qualquer << >>"
    # v@idx[] : índice calculado sem parênteses
    if tok.type == L.ACOL and _eh(anterior, L.ID) and anterior.tokenIndex > 0 \
            and fluxo.get(anterior.tokenIndex - 1).type == L.ARROBA:
        return (f"o índice que não é literal nem nome vai entre parênteses: "
                f"escreva @({anterior.text}[...])")
    # palavra reservada usada como nome
    if tok.type == L.EH and _eh(anterior, L.USA):
        return "falta o nome do parâmetro depois de 'usa' (escreva usa nome é TIPO)"
    if tok.type == L.EH and _palavra_reservada(anterior):
        return f"'{anterior.text}' é palavra reservada e não pode ser usada como nome"
    if _palavra_reservada(tok) and _eh(seguinte, L.EH):
        return f"'{texto}' é palavra reservada e não pode ser usada como nome"
    linha = _sentenca_ate(fluxo, tok)      # tokens da sentença antes de 'tok'
    # contrario solto: não segue o bloco de um quando
    if tok.type == L.CONTRARIO and (anterior is None or anterior.type in (L.NL, L.ABRE, L.FECHA)
                                    or anterior.type in FIM_DE_EXPRESSAO):
        if linha and linha[0].type == L.QUANDO:
            return "falta o bloco << ... >> do 'quando' antes do 'contrario'"
        return ("'contrario' precisa vir logo depois do bloco de um 'quando': "
                "quando CONDIÇÃO << ... >> contrario << ... >>")
    # cabeçalhos de conte e de receita
    if linha and linha[0].type == L.CONTE and _conte_mal_formado(linha, tok, anterior, seguinte):
        var = linha[1].text if len(linha) > 1 else 'i'
        return f"o 'conte' se escreve: conte {var} em INÍCIO até FIM << ... >>"
    if linha and linha[0].type == L.RECEITA and len(linha) > 1:
        nome = linha[1].text
        # receita f(x é inteiro) / receita f usa (x é inteiro)
        if tok.type == L.APAR and (len(linha) == 2 or anterior.type in (L.USA, L.VIRG)):
            if len(linha) == 2 and _eh(seguinte, L.FPAR):
                return (f"receita sem parâmetros não leva parênteses: escreva "
                        f"receita {nome} << ... >> ou receita {nome} dá TIPO << ... >>")
            return (f"os parâmetros vêm depois de 'usa', sem parênteses: "
                    f"receita {nome} usa a é inteiro, b é inteiro dá TIPO << ... >>")
        # usa / dá / exige repetidos ou fora de ordem
        partes = {t.type for t in linha}
        if tok.type == L.USA and L.USA in partes and not partes & {L.DA, L.EXIGE}:
            return ("os parâmetros vêm num só 'usa', separados por vírgula: "
                    "usa a é inteiro, b é inteiro")
        depois = {L.USA: {L.USA, L.DA, L.EXIGE}, L.DA: {L.DA, L.EXIGE}, L.EXIGE: {L.EXIGE}}
        if tok.type in depois and partes & depois[tok.type]:
            return (f"a ordem do cabeçalho é: receita {nome} usa PARÂMETROS dá TIPO "
                    f"exige CONDIÇÃO << ... >> (cada parte é opcional, mas vem nessa ordem)")
    # palavras de outras linguagens (if, else, while, return, print...)
    for t in (tok, anterior):
        if _eh(t, L.ID) and t.text.lower() in ESTRANGEIRAS:
            return f"'{t.text}' não existe na Quipo: use '{ESTRANGEIRAS[t.text.lower()]}'"
    # a < b < c
    if tok.type in COMPARACOES and _comparacao_anterior(fluxo, tok):
        return "comparações não se encadeiam: escreva, por exemplo, a <= b .e. b <= c"
    # um nome sozinho na linha: provavelmente uma chamada sem colchetes
    if tok.type == L.NL and _eh(anterior, L.ID) and _inicio_da_linha(fluxo, anterior):
        return f"sentença incompleta: para chamar uma receita escreva {anterior.text}[...]"
    # v[1] recebe ...
    if tok.type == L.RECEBE and _eh(anterior, L.FCOL):
        return f"posição de fileira usa '@': escreva {_nome_antes_do_colchete(fluxo, anterior)}@índice recebe ..."
    if tok.type == L.NL:
        return "sentença incompleta"
    # f(x)
    if tok.type == L.APAR and _eh(anterior, L.ID):
        return f"chamadas usam colchetes: escreva {anterior.text}[...]"
    # x = 5
    if tok.type == L.IGUAL:
        return "para atribuir use 'recebe' (o '=' só compara)"
    # a > 0 e b > 0
    for t in (tok, anterior):
        if _eh(t, L.ID) and t.text in LOGICOS_POR_EXTENSO:
            return f"o operador lógico se escreve '{LOGICOS_POR_EXTENSO[t.text]}'"
    # v[1] numa expressão
    if tok.type == L.ACOL and _eh(anterior, L.ID):
        return f"posição de fileira usa '@': escreva {anterior.text}@índice"
    if _palavra_reservada(tok) and _espera_nome(parser):
        return f"'{texto}' é palavra reservada e não pode ser usada como nome"
    return f"símbolo inesperado '{texto}'"


# ------------------------------------------------------------- auxiliares
def _eh(tok, tipo):
    return tok is not None and tok.type == tipo


def _palavra_reservada(tok):
    return tok is not None and tok.type not in (L.ID, -1) and tok.text.isalpha()


def _espera_nome(parser):
    try:
        return L.ID in parser.getExpectedTokens()
    except Exception:
        return False


def _dentro_de_bloco(fluxo, tok):
    nivel = 0
    for k in range(tok.tokenIndex):
        t = fluxo.get(k).type
        nivel += (t == L.ABRE) - (t == L.FECHA)
    return nivel > 0


def _inicio_da_linha(fluxo, tok):
    return tok.tokenIndex == 0 or fluxo.get(tok.tokenIndex - 1).type in (L.NL, L.ABRE)


def _sentenca_ate(fluxo, tok):
    """Tokens da sentença atual que vêm antes de 'tok' (desde o último NL ou '<<')."""
    k = tok.tokenIndex
    while k > 0 and fluxo.get(k - 1).type not in (L.NL, L.ABRE):
        k -= 1
    return [fluxo.get(j) for j in range(k, tok.tokenIndex)]


def _conte_mal_formado(linha, tok, anterior, seguinte):
    """O erro está na parte 'conte i em INÍCIO até' do cabeçalho de um conte?

    'linha' começa com 'conte' e não pode ter chegado ao 'até'. Erros dentro da
    expressão do INÍCIO (como v[1] ou f(x)) ficam para as outras dicas."""
    if any(t.type == L.ATE for t in linha):
        return False
    if len(linha) == 1:                    # conte ? : falta o nome da variável
        return not (_palavra_reservada(tok) and _eh(seguinte, L.EM))
    if len(linha) == 2:                    # conte i ? : falta o 'em' (i de 1, i = 1...)
        return True
    # conte i em INÍCIO ? : o INÍCIO terminou e não veio o 'até'
    return (anterior.type in FIM_DE_EXPRESSAO | {L.EM}
            and tok.type not in (L.ATE, L.ACOL, L.APAR))


def _nome_antes_do_colchete(fluxo, fecha):
    k = fecha.tokenIndex
    while k > 0 and fluxo.get(k).type != L.ACOL:
        k -= 1
    return fluxo.get(k - 1).text if k > 0 else 'v'


def _comparacao_anterior(fluxo, tok):
    """Há outra comparação antes deste token, na mesma expressão?"""
    k, nivel = tok.tokenIndex - 1, 0
    parada = {L.E_LOG, L.OU_LOG, L.NAO, L.VALE, L.RECEBE, L.VIRG, L.ACOL, L.NL,
              L.QUANDO, L.DURANTE, L.ABRE}
    while k >= 0:
        t = fluxo.get(k)
        if t.type == L.FPAR:
            nivel += 1
        elif t.type == L.APAR:
            if nivel == 0:
                return False
            nivel -= 1
        elif nivel == 0 and t.type in parada:
            return False
        elif nivel == 0 and t.type in COMPARACOES:
            return True
        k -= 1
    return False
