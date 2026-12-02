"""FASE 2: análise sintática.

A gramática está em gramatica/QuipoParser.g4; o ANTLR gera o parser
(gerado/QuipoParser.py), que monta a árvore sintática. A análise para no
primeiro erro sintático, e a mensagem procura dizer como corrigi-lo.
"""
import re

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

TIPOS_BASICOS = {L.T_INTEIRO, L.T_REAL, L.T_TEXTO, L.T_LOGICO}
LITERAIS = {L.INT_LIT, L.REAL_LIT, L.TEXTO_LIT, L.VERDADE, L.MENTIRA}
ARITMETICOS = {L.MAIS, L.MENOS, L.VEZES, L.BARRA, L.POT}

# Operadores de dois símbolos de outras linguagens (escritos colados) e o da Quipo.
PARES = {'<>': '~=', '/=': '~=', '=>': '>=', '=<': '<='}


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
    aberto = _bloco_aberto(fluxo, tok)
    if tok.type in (L.RECEITA, L.FICHA, L.TIPO) and aberto is not None:
        return (f"'{texto}' só pode ser declarada no nível do arquivo, fora de qualquer << >> "
                f"(o bloco aberto com '<<' na linha {aberto} ainda não foi fechado)")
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
                    f"receita {nome} usa NOME é TIPO, NOME é TIPO dá TIPO << ... >>")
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
        if _eh(t, L.ID) and t.text.lower() in ESTRANGEIRAS and not _declarado_antes(fluxo, t):
            return f"'{t.text}' não existe na Quipo: use '{ESTRANGEIRAS[t.text.lower()]}'"
    # <> /= => =< (dois símbolos colados)
    if anterior is not None and anterior.stop + 1 == tok.start \
            and PARES.get(anterior.text + texto):
        return f"'{anterior.text + texto}' não existe na Quipo: use '{PARES[anterior.text + texto]}'"
    # a < b < c
    if tok.type in COMPARACOES and _comparacao_anterior(fluxo, tok):
        return "comparações não se encadeiam: escreva, por exemplo, a <= b .e. b <= c"
    # um nome sozinho na linha: provavelmente uma chamada sem colchetes
    if tok.type == L.NL and _eh(anterior, L.ID) and _inicio_da_linha(fluxo, anterior):
        return f"sentença incompleta: para chamar uma receita escreva {anterior.text}[...]"
    # v[1] recebe ...
    if tok.type == L.RECEBE and _eh(anterior, L.FCOL):
        return f"posição de fileira usa '@': escreva {_nome_antes_do_colchete(fluxo, anterior)}@índice recebe ..."
    # quando x > 0 (NL) << : o '<<' foi para a linha de baixo
    if tok.type == L.NL and linha and _cabecalho_completo(linha, anterior):
        return "o '<<' que abre o bloco fica na mesma linha do cabeçalho"
    if tok.type == L.NL:
        return "sentença incompleta"
    # f(x)
    if tok.type == L.APAR and _eh(anterior, L.ID):
        return f"chamadas usam colchetes: escreva {anterior.text}[...]"
    # x é inteiro = 5
    if tok.type == L.IGUAL and _declaracao_sem_valor(linha):
        valor = seguinte.text if seguinte is not None and seguinte.type in LITERAIS | {L.ID} else '...'
        return (f"o valor inicial usa 'vale', não '=': escreva "
                f"{_texto_de(linha)} vale {valor}")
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
    dica = _dica_de_tipo(fluxo, tok, anterior, linha) or _dica_de_escrita(tok, anterior, seguinte, linha)
    if dica:
        return dica
    if _palavra_reservada(tok) and parser.getCurrentToken() is tok and _espera_nome(parser):
        return f"'{texto}' é palavra reservada e não pode ser usada como nome"
    return f"símbolo inesperado '{texto}'"


def _dica_de_tipo(fluxo, tok, anterior, linha):
    """Erros na escrita de uma declaração: fileira, tipo e 'é' faltando."""
    if tok.type == L.FILEIRA and _eh(anterior, L.DE):
        return "não há fileira de fileira: o elemento é tipo básico, tipo com faixa ou ficha"
    if tok.type == L.FILEIRA and _eh(anterior, L.DA):
        return "uma receita devolve tipo básico ou tipo com faixa (não se devolve fileira nem ficha)"
    if _eh(anterior, L.FILEIRA) and tok.type not in (L.INT_LIT, L.MENOS, L.ID):
        return "a fileira se escreve: fileira INÍCIO até FIM de TIPO"
    if _eh(anterior, L.ID) and _inicio_da_linha(fluxo, anterior):
        if tok.type == L.VALE:
            return f"falta o tipo: escreva {anterior.text} é TIPO vale ..."
        if tok.type in TIPOS_BASICOS and anterior.text.endswith('é') and len(anterior.text) > 1:
            return f"falta espaço antes do 'é': escreva {anterior.text[:-1]} é {tok.text} ..."
        if tok.type in TIPOS_BASICOS:
            return f"falta o 'é': escreva {anterior.text} é {tok.text} ..."
    if tok.type in LITERAIS and _declaracao_sem_valor(linha):
        return (f"para dar valor inicial use 'vale': escreva "
                f"{_texto_de(linha)} vale {tok.text}")
    return None


def _dica_de_escrita(tok, anterior, seguinte, linha):
    """Números, índices e literais escritos como em outras linguagens."""
    tipos = [t.type for t in linha]
    # v@i+1 recebe 2 (no começo da sentença; numa expressão v@i+1 é válido)
    if tok.type in ARITMETICOS and len(linha) >= 3 and tipos[1] == L.ARROBA \
            and L.RECEBE not in tipos and tipos[-2:] in ([L.ARROBA, L.ID], [L.ARROBA, L.INT_LIT]):
        resto = seguinte.text if seguinte is not None and seguinte.type in (L.ID, L.INT_LIT) else '...'
        return (f"índice calculado vai entre parênteses: escreva "
                f"{linha[0].text}@({anterior.text} {tok.text} {resto}) recebe ...")
    if tok.type == L.ID and len(linha) >= 3 and tipos[-2:] == [L.ARROBA, L.MENOS]:
        return (f"nome com sinal no índice vai entre parênteses: escreva "
                f"{linha[-3].text}@(-{tok.text})")
    # pulando p / fixo em A: só literal
    if tok.type in (L.ID, L.APAR):
        sem_sinal = tipos[:-1] if tipos[-1:] == [L.MENOS] else tipos
        if sem_sinal[-1:] == [L.PULANDO]:
            return "o passo do 'pulando' precisa ser um número inteiro escrito direto (ex.: pulando 2)"
        if sem_sinal[-2:] == [L.FIXO, L.EM]:
            return "o valor de 'fixo em' precisa ser um literal (ex.: fixo em 10)"
    # 1.5e3
    if tok.type == L.ID and re.fullmatch(r'[eE][0-9]+', tok.text) \
            and anterior is not None and anterior.type in (L.REAL_LIT, L.INT_LIT):
        return "não há notação científica: escreva o número por extenso (1.5e3 → 1500.0)"
    # 3,14
    if tok.type == L.VIRG and _eh(anterior, L.INT_LIT) and (L.VALE in tipos or L.FIXO in tipos):
        depois = seguinte.text if _eh(seguinte, L.INT_LIT) else '14'
        return f"o real usa ponto, não vírgula: escreva {anterior.text}.{depois}"
    # a = .nao. b
    if tok.type == L.NAO and anterior is not None and anterior.type in COMPARACOES:
        return "depois de comparação a negação vai entre parênteses: a = (.nao. b)"
    # quando x > 0 mostre[x]
    if linha and linha[0].type in (L.QUANDO, L.DURANTE) and len(linha) > 1 \
            and tok.type != L.ABRE and anterior.type in FIM_DE_EXPRESSAO:
        if _eh(seguinte, L.ABRE):            # quando x > 0 entao << ... >>
            return (f"'{tok.text}' não existe na Quipo: depois da condição vem direto o '<<' "
                    f"({linha[0].text} CONDIÇÃO << ... >>)")
        return f"falta '<<' depois da condição: {linha[0].text} CONDIÇÃO << ... >>"
    return None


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


def _bloco_aberto(fluxo, tok):
    """Linha do '<<' mais interno ainda aberto antes de 'tok' (ou None)."""
    abertos = []
    for k in range(tok.tokenIndex):
        t = fluxo.get(k)
        if t.type == L.ABRE:
            abertos.append(t.line)
        elif t.type == L.FECHA and abertos:
            abertos.pop()
    return abertos[-1] if abertos else None


def _declarado_antes(fluxo, tok):
    """O nome já apareceu antes como 'nome é ...'? (então é um nome válido do programa)"""
    for k in range(tok.tokenIndex - 1):
        a = fluxo.get(k)
        if a.type == L.ID and a.text == tok.text and fluxo.get(k + 1).type == L.EH:
            return True
    return False


def _cabecalho_completo(linha, anterior):
    """A linha é o cabeçalho de um bloco que terminou sem o '<<'?"""
    fim = FIM_DE_EXPRESSAO | TIPOS_BASICOS
    if linha[0].type in (L.QUANDO, L.DURANTE, L.CONTE, L.RECEITA):
        return anterior.type in fim
    return anterior.type == L.CONTRARIO


def _declaracao_sem_valor(linha):
    """A linha é 'nome é TIPO' (ainda sem 'vale' nem 'fixo em')?"""
    tipos = [t.type for t in linha]
    return (len(linha) >= 3 and tipos[0] == L.ID and tipos[1] == L.EH
            and not {L.VALE, L.FIXO, L.RECEBE} & set(tipos))


def _texto_de(linha):
    return ' '.join(t.text for t in linha)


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
