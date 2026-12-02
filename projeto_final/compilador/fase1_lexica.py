"""Quipo — fase 1: análise léxica.

O analisador léxico é gerado pelo ANTLR a partir de gramatica/QuipoLexer.g4.
Os símbolos de outras linguagens (==, &&, {, ;, %, 1e-6, .and. ...) são
tokens próprios da gramática, reconhecidos só para que esta fase escreva o
erro com a forma certa da Quipo.
"""
import unicodedata
from decimal import Decimal

from antlr4 import CommonTokenStream, InputStream

from QuipoLexer import QuipoLexer
from tipos import normaliza

L = QuipoLexer

SUGESTAO_SIMBOLO = {
    "==": "use = para comparar",
    "!=": "use ~= para diferente",
    "<>": "use ~= para diferente",
    "&&": "use .e.",
    "||": "use .ou.",
    "!": "use .não.",
    "{": "blocos usam << e >>",
    "}": "blocos usam << e >>",
    ";": "escreva uma sentença por linha",
    ":=": "a atribuição é feita com recebe",
    "%": "use resto",
    "..": "faixas usam até (1 até 10)",
}

# Caracteres soltos (token ERRO_CARACTERE) que têm uma forma certa na Quipo.
# O '.' depende dos vizinhos e é tratado em dica_do_ponto.
SUGESTAO_CARACTERE = {
    "~": "para negar use .não. (o diferente é ~=, com o = colado)",
    "&": "use .e.",
    "|": "use .ou.",
}

ESCAPES = "nt\"\\"


def tokens(fonte):
    """Normaliza o fonte (NFC) e devolve o fluxo de tokens já lido."""
    fonte = unicodedata.normalize("NFC", fonte)
    lexer = QuipoLexer(InputStream(fonte))
    lexer.removeErrorListeners()
    fluxo = CommonTokenStream(lexer)
    fluxo.fill()
    return fluxo


def por_extenso(numero):
    """1e-6 -> 0.000001; 2.5E3 -> 2500.0 (sempre com ponto decimal).

    Um número muito longo (1e400) aparece abreviado, para a mensagem não
    despejar centenas de dígitos."""
    texto = format(Decimal(numero), "f")
    if "." not in texto:
        texto += ".0"
    return texto if len(texto) <= 30 else texto[:20] + "..."


def erros_lexicos(fluxo):
    """Lista de (linha, mensagem) para cada token de erro."""
    erros = []
    toks = fluxo.tokens
    for i, t in enumerate(toks):
        if t.type == L.ERRO_SIMBOLO:
            erros.append((t.line, f"Erro léxico na linha {t.line}: '{t.text}' não existe na Quipo; {SUGESTAO_SIMBOLO[t.text]}"))
        elif t.type == L.ERRO_CIENTIFICO:
            erros.append((t.line, f"Erro léxico na linha {t.line}: '{t.text}' não existe; escreva o real por extenso ({por_extenso(t.text)})"))
        elif t.type == L.ERRO_TEXTO:
            erros.append((t.line, f"Erro léxico na linha {t.line}: {erro_de_texto(t.text)}"))
        elif t.type == L.OP_PONTO_INVALIDO:
            erros.append((t.line, f"Erro léxico na linha {t.line}: '{t.text}' não existe; os lógicos são .e. .ou. .não."))
        elif t.type == L.ERRO_CARACTERE:
            anterior = toks[i - 1] if i > 0 else None
            seguinte = toks[i + 1] if i + 1 < len(toks) else None
            erros.append((t.line, f"Erro léxico na linha {t.line}: {erro_de_caractere(toks, t, anterior, seguinte)}"))
    return erros


def erro_de_texto(texto):
    """Texto mal formado: diz se o problema é um escape inválido ou a aspa que falta."""
    i = 1
    while i < len(texto):
        if texto[i] == "\\":
            if i + 1 < len(texto) and texto[i + 1] not in ESCAPES:
                return f"escape inválido '\\{texto[i + 1]}' no texto (escapes aceitos: \\n \\t \\\" \\\\)"
            i += 2
        elif texto[i] == '"':
            break
        else:
            i += 1
    return "texto sem aspas de fechamento (o texto fica numa linha só, entre aspas)"


def colado(a, b):
    """Os dois tokens estão escritos um logo depois do outro, sem espaço?"""
    return a is not None and b is not None and a.stop + 1 == b.start


def declarado_antes(toks, nome):
    """O nome aparece antes como 'nome é ...' (declarado pelo programa)?"""
    alvo = normaliza(nome.text)
    return any(a.type == L.ID and normaliza(a.text) == alvo and b.type == L.EH
               for a, b in zip(toks[:nome.tokenIndex], toks[1:nome.tokenIndex + 1]))


def erro_de_caractere(toks, t, anterior, seguinte):
    c = t.text
    if c in SUGESTAO_CARACTERE:
        return f"'{c}' não existe na Quipo; {SUGESTAO_CARACTERE[c]}"
    if c == ".":
        return dica_do_ponto(toks, t, anterior, seguinte)
    return f"caractere inválido '{c}'"


def dica_do_ponto(toks, t, anterior, seguinte):
    """Um '.' solto: real escrito pela metade (.5, 5.) ou campo e posição como em outras
    linguagens (p.nome, v.1; só quando p ou v foi declarado, para não dar dica em texto
    que nem é programa, como 'media.qpo')."""
    depois_de_nome = colado(anterior, t) and anterior.type == L.ID and declarado_antes(toks, anterior)
    if depois_de_nome and colado(t, seguinte) and seguinte.type == L.ID:
        return f"o campo de ficha usa ':', não '.': escreva {anterior.text}:{seguinte.text}"
    if depois_de_nome and colado(t, seguinte) and seguinte.type == L.INT_LIT:
        return f"a posição de fileira usa '@', não '.': escreva {anterior.text}@{seguinte.text}"
    if colado(anterior, t) and anterior.type == L.INT_LIT:
        return (f"'{anterior.text}.' não é um real: escreva {anterior.text}.0 "
                f"(dígitos dos dois lados do ponto)")
    if colado(t, seguinte) and seguinte.type == L.INT_LIT:
        return (f"'.{seguinte.text}' não é um real: escreva 0.{seguinte.text} "
                f"(dígitos dos dois lados do ponto)")
    return "caractere inválido '.'"
