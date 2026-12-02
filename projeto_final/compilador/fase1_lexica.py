"""FASE 1: análise léxica.

As regras dos tokens estão em gramatica/QuipoLexer.g4; o ANTLR gera o
analisador (gerado/QuipoLexer.py). Aqui o texto é quebrado em tokens e os
erros léxicos são procurados. Todos os erros léxicos são informados de uma vez.
"""
import math

from antlr4 import CommonTokenStream, InputStream
from gerado.QuipoLexer import QuipoLexer as L

from erros import ErroCompilacao

MAIOR_INTEIRO = 2**31 - 1

# Símbolos de outras linguagens (token HABITO do lexer) e a correção sugerida.
DICAS = {
    '==': "use '=' para comparar",
    '!=': "use '~=' para 'diferente'",
    '&&': "use '.e.'",
    '||': "use '.ou.'",
    '!': "use '.nao.'",
    '~': "use '.nao.' para negar",
    '/\\': "use '.e.'",
    '\\/': "use '.ou.'",
    '{': "blocos usam '<<' e '>>'",
    '}': "blocos usam '<<' e '>>'",
    ';': "escreva uma sentença por linha",
    ':=': "para atribuir use 'recebe'",
    '%': "use 'resto'",
    '..': "faixas usam 'até' (ex.: 1 até 10)",
}


def analisar(texto):
    """Devolve o fluxo de tokens do programa ou lança ErroCompilacao."""
    lexer = L(InputStream(texto))
    lexer.removeErrorListeners()
    fluxo = CommonTokenStream(lexer)
    fluxo.fill()
    erros = []
    linha_ignorada = 0           # depois de um texto mal formado, ignora o resto da linha
    for t in fluxo.tokens:
        if linha_ignorada and t.line == linha_ignorada and t.type != L.NL:
            continue
        linha_ignorada = 0
        if t.type == L.ERRO:
            erros.append((t.line, f"símbolo inválido '{t.text}'"))
        elif t.type == L.HABITO:
            erros.append((t.line, f"'{t.text}' não existe na Quipo: {DICAS[t.text]}"))
        elif t.type == L.TEXTO_ABERTO:
            erros.append((t.line, _erro_de_texto(fluxo, t)))
            linha_ignorada = t.line
        elif t.type == L.INT_LIT and int(t.text) > MAIOR_INTEIRO:
            erros.append((t.line, f"o número {_curto(t.text)} não cabe em inteiro "
                                  f"(máximo {MAIOR_INTEIRO})"))
        elif t.type == L.REAL_LIT and math.isinf(float(t.text)):
            erros.append((t.line, f"o número {_curto(t.text)} não cabe em real "
                                  f"(máximo cerca de 1.8e308)"))
    if erros:
        raise ErroCompilacao([f"Erro léxico na linha {n}: {m}" for n, m in erros])
    fluxo.reset()
    return fluxo


def _curto(numero):
    """Número muito longo é abreviado na mensagem (não despeja milhares de dígitos)."""
    return numero if len(numero) <= 30 else numero[:20] + '...'


def _erro_de_texto(fluxo, tok):
    """Texto sem aspas de fechamento ou com escape inválido (ex.: "a\\q")."""
    seguinte = fluxo.get(tok.tokenIndex + 1) if tok.tokenIndex + 1 < len(fluxo.tokens) else None
    if seguinte is not None and seguinte.text == '\\' and seguinte.line == tok.line:
        resto = _resto_da_linha(tok)
        esc = resto[resto.find('\\', len(tok.text) - 1):][:2] if '\\' in resto else '\\'
        return f"escape inválido '{esc}' no texto (escapes aceitos: \\n \\t \\\" \\\\)"
    return "texto sem aspas de fechamento: feche com \" na mesma linha"


def _resto_da_linha(tok):
    entrada = tok.getInputStream()
    fim = tok.start
    while fim < entrada.size and entrada.getText(fim, fim) != '\n':
        fim += 1
    return entrada.getText(tok.start, fim - 1)


def decodificar_texto(lexema):
    """Converte o lexema de um literal texto (com aspas e escapes) no texto em si."""
    escapes = {'n': '\n', 't': '\t', '"': '"', '\\': '\\'}
    corpo, saida, i = lexema[1:-1], [], 0
    while i < len(corpo):
        if corpo[i] == '\\' and i + 1 < len(corpo):
            saida.append(escapes[corpo[i + 1]])
            i += 2
        else:
            saida.append(corpo[i])
            i += 1
    return ''.join(saida)
