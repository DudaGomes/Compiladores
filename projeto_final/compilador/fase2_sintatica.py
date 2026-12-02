"""Quipo — fase 2: análise sintática.

O analisador sintático é gerado pelo ANTLR a partir de gramatica/QuipoParser.g4
(a gramática do Apêndice A da especificação). A precedência dos operadores
está na própria cadeia de regras: expr -> ou -> e -> nao -> igualdade ->
relacional -> aditiva -> mult -> unaria -> potencia -> posfixa -> primaria.

A análise para no primeiro erro sintático (depois dele, a árvore fica
incompleta e os erros seguintes seriam ruído). A mensagem troca o texto
padrão do ANTLR por uma dica de como escrever na Quipo, principalmente
quando o erro vem de um hábito de outra linguagem.
"""
from antlr4 import Token
from antlr4.error.ErrorListener import ErrorListener

from QuipoLexer import QuipoLexer
from QuipoParser import QuipoParser
from tipos import normaliza

L = QuipoLexer

# Palavras de outras linguagens (já normalizadas) e a forma da Quipo.
SUGESTAO_PALAVRA = {
    "e": "'e' não é operador; para a conjunção use .e.",
    "ou": "'ou' não é operador; use .ou.",
    "nao": "'não' não é operador; use .não.",
    "and": "'and' não existe; use .e.",
    "or": "'or' não existe; use .ou.",
    "not": "'not' não existe; use .não.",
    "se": "'se' não existe; a condicional é quando c << ... >>",
    "senao": "'senão' não existe; use contrario",
    "elif": "'elif' não existe; use contrario quando c << ... >>",
    "enquanto": "'enquanto' não existe; use durante c << ... >>",
    "para": "'para' não existe; use conte i em 1 até 10 << ... >>",
    "while": "'while' não existe; use durante c << ... >>",
    "for": "'for' não existe; use conte i em 1 até 10 << ... >>",
    "if": "'if' não existe; use quando c << ... >>",
    "else": "'else' não existe; use contrario",
    "break": "'break' não existe; use basta",
    "def": "'def' não existe; use receita nome usa ... dá TIPO << ... >>",
    "function": "'function' não existe; use receita nome usa ... dá TIPO << ... >>",
    "print": "'print' não existe; use mostre[...]",
    "escreva": "'escreva' não existe; use mostre[...]",
    "leia": "'leia' não existe; use pegue_inteiro[], pegue_real[] ou pegue_texto[]",
    "input": "'input' não existe; use pegue_inteiro[], pegue_real[] ou pegue_texto[]",
    "return": "'return' não existe; use devolva",
    "retorne": "'retorne' não existe; use devolva",
    "true": "'true' não existe; use verdade",
    "false": "'false' não existe; use mentira",
    "verdadeiro": "'verdadeiro' não existe; use verdade",
    "falso": "'falso' não existe; use mentira",
    "int": "'int' não existe; use inteiro",
    "float": "'float' não existe; use real",
    "string": "'string' não existe; use texto",
    "bool": "'bool' não existe; use lógico",
    "var": "'var' não existe; declare com nome é TIPO",
}

COMPARACOES = {L.MENOR, L.MENOR_IG, L.MAIOR, L.MAIOR_IG, L.IGUAL, L.DIFERENTE}

# Tokens com que uma expressão (ou uma sentença simples) pode terminar.
FIM_DE_EXPRESSAO = {L.INT_LIT, L.REAL_LIT, L.TEXTO_LIT, L.VERDADE, L.MENTIRA, L.ID, L.FPAR, L.FCOL}


class _Parada(Exception):
    pass


class Coletor(ErrorListener):
    """Recebe o primeiro erro do parser do ANTLR e o transforma em mensagem."""

    def __init__(self):
        self.erros = []

    def syntaxError(self, recognizer, tok, line, column, msg, e):
        if tok is None or tok.type == Token.EOF:
            line, texto = fim_do_programa(recognizer.getTokenStream())
        else:
            texto = explica(recognizer, tok)
        self.erros.append((line, f"Erro sintático na linha {line}: {texto}"))
        raise _Parada()


def analisa(fluxo):
    """Monta a árvore sintática. Devolve (árvore, erros)."""
    parser = QuipoParser(fluxo)
    parser.removeErrorListeners()
    col = Coletor()
    parser.addErrorListener(col)
    try:
        arvore = parser.programa()
    except _Parada:
        return None, col.erros
    return arvore, col.erros


def fim_do_programa(fluxo):
    """O programa acabou no meio de algo: aponta a última linha com código e o '<<' aberto."""
    abertos, ultima = [], 1
    for t in fluxo.tokens:
        if t.type == L.ABRE:
            abertos.append(t.line)
        elif t.type == L.FECHA and abertos:
            abertos.pop()
        if t.type not in (L.NL, Token.EOF):
            ultima = t.line
    if abertos:
        return ultima, (f"o programa terminou antes do esperado: o bloco aberto com '<<' "
                        f"na linha {abertos[-1]} não foi fechado com '>>'")
    return ultima, "o programa terminou antes do esperado: a sentença está incompleta"


def explica(parser, tok):
    """Mensagem para o token inesperado 'tok'. Os casos são testados em ordem."""
    fluxo = parser.getTokenStream()
    anterior = fluxo.get(tok.tokenIndex - 1) if tok.tokenIndex > 0 else None
    seguinte = fluxo.get(tok.tokenIndex + 1) if tok.tokenIndex + 1 < len(fluxo.tokens) else None
    texto = tok.text

    # declarações que só existem no nível do arquivo
    if tok.type in (L.RECEITA, L.FICHA, L.TIPO) and dentro_de_bloco(fluxo, tok):
        return f"'{texto}' só pode ser declarada no nível do arquivo, fora de qualquer << >>"
    # palavra reservada usada como nome
    if tok.type == L.EH and eh(anterior, L.USA):
        return "falta o nome do parâmetro depois de 'usa' (escreva usa nome é TIPO)"
    if tok.type == L.EH and palavra_reservada(anterior):
        return f"'{anterior.text}' é palavra reservada e não pode ser usada como nome"
    if palavra_reservada(tok) and eh(seguinte, L.EH):
        return f"'{texto}' é palavra reservada e não pode ser usada como nome"
    linha = sentenca_ate(fluxo, tok)
    # contrario solto: não segue o bloco de um quando
    if tok.type == L.CONTRARIO and (anterior is None or anterior.type in (L.NL, L.ABRE, L.FECHA)
                                    or anterior.type in FIM_DE_EXPRESSAO):
        if linha and linha[0].type == L.QUANDO:
            return "falta o bloco << ... >> do 'quando' antes do 'contrario'"
        return ("'contrario' precisa vir logo depois do bloco de um 'quando': "
                "quando CONDIÇÃO << ... >> contrario << ... >>")
    # cabeçalhos de conte e de receita
    if linha and linha[0].type == L.CONTE and conte_mal_formado(linha, tok, anterior, seguinte):
        var = linha[1].text if len(linha) > 1 else "i"
        return f"o 'conte' se escreve: conte {var} em INÍCIO até FIM << ... >>"
    if linha and linha[0].type == L.RECEITA and len(linha) > 1:
        nome = linha[1].text
        if tok.type == L.APAR and (len(linha) == 2 or anterior.type in (L.USA, L.VIRGULA)):
            if len(linha) == 2 and eh(seguinte, L.FPAR):
                return (f"receita sem parâmetros não leva parênteses: escreva "
                        f"receita {nome} << ... >> ou receita {nome} dá TIPO << ... >>")
            return (f"os parâmetros vêm depois de 'usa', sem parênteses: "
                    f"receita {nome} usa a é inteiro, b é inteiro dá TIPO << ... >>")
        partes = {t.type for t in linha}
        if tok.type == L.USA and L.USA in partes and not partes & {L.DA, L.EXIGE, L.GARANTE}:
            return "os parâmetros vêm num só 'usa', separados por vírgula: usa a é inteiro, b é inteiro"
        depois = {L.USA: {L.USA, L.DA, L.EXIGE, L.GARANTE}, L.DA: {L.DA, L.EXIGE, L.GARANTE},
                  L.EXIGE: {L.EXIGE, L.GARANTE}, L.GARANTE: {L.GARANTE}}
        if tok.type in depois and partes & depois[tok.type]:
            return (f"a ordem do cabeçalho é: receita {nome} usa PARÂMETROS dá TIPO exige CONDIÇÃO "
                    f"garante CONDIÇÃO << ... >> (cada parte é opcional, mas vem nessa ordem)")
    # x = 5
    if tok.type == L.IGUAL and anterior is not None and anterior.type in (L.ID, L.FCOL, L.INT_LIT) \
            and inicio_da_linha_ate(fluxo, anterior):
        return "'=' só compara; a atribuição é feita com recebe (x recebe 5)"
    # palavras de outras linguagens (if, else, while, return, print...) e e/ou/não soltos
    for t in (tok, anterior):
        if eh(t, L.ID) and normaliza(t.text) in SUGESTAO_PALAVRA:
            return SUGESTAO_PALAVRA[normaliza(t.text)]
    # a < b < c
    if tok.type in COMPARACOES and comparacao_anterior(fluxo, tok):
        return f"'{texto}' inesperado: comparações não se encadeiam; use a < b .e. b < c"
    # um nome sozinho na linha: provavelmente uma chamada sem colchetes
    if tok.type == L.NL and eh(anterior, L.ID) and inicio_da_linha(fluxo, anterior):
        return f"sentença incompleta: para chamar uma receita escreva {anterior.text}[...]"
    # v[1] recebe ...
    if tok.type == L.RECEBE and eh(anterior, L.FCOL):
        return (f"não se atribui a uma chamada; posição de fileira usa @: "
                f"{nome_antes_do_colchete(fluxo, anterior)}@1 recebe ...")
    if tok.type == L.NL:
        return "a linha terminou antes do esperado (não há continuação de linha)"
    # f(x)
    if tok.type == L.APAR:
        return "'(' inesperado: chamadas usam colchetes, como mostre[x]"
    # v[1] numa expressão
    if tok.type == L.ACOL and eh(anterior, L.ID):
        return f"'[' inesperado: posição de fileira usa @ ({anterior.text}@1), chamada usa nome[...]"
    if tok.type == L.IGUAL:
        return "'=' só compara; a atribuição é feita com recebe (x recebe 5)"
    if palavra_reservada(tok) and espera_nome(parser):
        return f"'{texto}' é palavra reservada e não pode ser usada como nome"
    return f"'{texto}' inesperado"


# ------------------------------------------------------------- auxiliares

def eh(tok, tipo):
    return tok is not None and tok.type == tipo


def palavra_reservada(tok):
    return tok is not None and tok.type not in (L.ID, Token.EOF) and tok.text.isalpha()


def espera_nome(parser):
    try:
        return L.ID in parser.getExpectedTokens()
    except Exception:
        return False


def dentro_de_bloco(fluxo, tok):
    nivel = 0
    for k in range(tok.tokenIndex):
        t = fluxo.get(k).type
        nivel += (t == L.ABRE) - (t == L.FECHA)
    return nivel > 0


def inicio_da_linha(fluxo, tok):
    return tok.tokenIndex == 0 or fluxo.get(tok.tokenIndex - 1).type in (L.NL, L.ABRE)


def inicio_da_linha_ate(fluxo, tok):
    """O token faz parte do alvo de uma atribuição (nome com seletores no começo da linha)?"""
    k = tok.tokenIndex
    while k > 0 and fluxo.get(k - 1).type not in (L.NL, L.ABRE):
        if fluxo.get(k - 1).type not in (L.ID, L.ARROBA, L.INT_LIT, L.DOIS_PONTOS, L.MENOS,
                                         L.ACOL, L.FCOL, L.APAR, L.FPAR, L.MAIS, L.VEZES):
            return False
        k -= 1
    return True


def sentenca_ate(fluxo, tok):
    """Tokens da sentença atual que vêm antes de 'tok' (desde o último NL ou '<<')."""
    k = tok.tokenIndex
    while k > 0 and fluxo.get(k - 1).type not in (L.NL, L.ABRE):
        k -= 1
    return [fluxo.get(j) for j in range(k, tok.tokenIndex)]


def conte_mal_formado(linha, tok, anterior, seguinte):
    """O erro está na parte 'conte i em INÍCIO até' do cabeçalho de um conte?"""
    if any(t.type == L.ATE for t in linha):
        return False
    if len(linha) == 1:                    # conte ? : falta o nome da variável
        return not (palavra_reservada(tok) and eh(seguinte, L.EM))
    if len(linha) == 2:                    # conte i ? : falta o 'em' (i de 1, i = 1...)
        return True
    return (anterior.type in FIM_DE_EXPRESSAO | {L.EM}
            and tok.type not in (L.ATE, L.ACOL, L.APAR))


def nome_antes_do_colchete(fluxo, fecha):
    k = fecha.tokenIndex
    while k > 0 and fluxo.get(k).type != L.ACOL:
        k -= 1
    return fluxo.get(k - 1).text if k > 0 else "v"


def comparacao_anterior(fluxo, tok):
    """Há outra comparação antes deste token, na mesma expressão?"""
    k, nivel = tok.tokenIndex - 1, 0
    parada = {L.OP_E, L.OP_OU, L.OP_NAO, L.VALE, L.RECEBE, L.VIRGULA, L.ACOL, L.NL,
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
