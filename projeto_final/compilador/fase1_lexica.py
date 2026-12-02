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


def tokens(fonte):
    """Normaliza o fonte (NFC) e devolve o fluxo de tokens já lido."""
    fonte = unicodedata.normalize("NFC", fonte)
    lexer = QuipoLexer(InputStream(fonte))
    lexer.removeErrorListeners()
    fluxo = CommonTokenStream(lexer)
    fluxo.fill()
    return fluxo


def por_extenso(numero):
    """1e-6 -> 0.000001; 2.5E3 -> 2500.0 (sempre com ponto decimal)."""
    texto = format(Decimal(numero), "f")
    if "." not in texto:
        texto += ".0"
    return texto


def erros_lexicos(fluxo):
    """Lista de (linha, mensagem) para cada token de erro."""
    erros = []
    for t in fluxo.tokens:
        if t.type == L.ERRO_SIMBOLO:
            erros.append((t.line, f"Erro léxico na linha {t.line}: '{t.text}' não existe na Quipo; {SUGESTAO_SIMBOLO[t.text]}"))
        elif t.type == L.ERRO_CIENTIFICO:
            erros.append((t.line, f"Erro léxico na linha {t.line}: '{t.text}' não existe; escreva o real por extenso ({por_extenso(t.text)})"))
        elif t.type == L.ERRO_TEXTO:
            erros.append((t.line, f"Erro léxico na linha {t.line}: texto com escape inválido ou sem aspas de fechamento"))
        elif t.type == L.OP_PONTO_INVALIDO:
            erros.append((t.line, f"Erro léxico na linha {t.line}: '{t.text}' não existe; os lógicos são .e. .ou. .não."))
        elif t.type == L.ERRO_CARACTERE:
            erros.append((t.line, f"Erro léxico na linha {t.line}: caractere inválido '{t.text}'"))
    return erros
