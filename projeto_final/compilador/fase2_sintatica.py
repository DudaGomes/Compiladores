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

# Palavras de outras linguagens que são só operadores lógicos: a dica vale mesmo
# quando o programa usa a palavra como nome (e, ou e nao são nomes livres).
LOGICOS_POR_EXTENSO = {"e", "ou", "nao", "and", "or", "not"}

COMPARACOES = {L.MENOR, L.MENOR_IG, L.MAIOR, L.MAIOR_IG, L.IGUAL, L.DIFERENTE}

# Tokens com que uma expressão (ou uma sentença simples) pode terminar.
FIM_DE_EXPRESSAO = {L.INT_LIT, L.REAL_LIT, L.TEXTO_LIT, L.VERDADE, L.MENTIRA, L.ID, L.FPAR, L.FCOL}

# Tokens com que uma expressão pode começar.
COMECO_DE_EXPRESSAO = {L.INT_LIT, L.REAL_LIT, L.TEXTO_LIT, L.VERDADE, L.MENTIRA, L.DEVOLVIDO,
                       L.ID, L.APAR, L.MENOS, L.OP_NAO}

TIPOS_BASICOS = {L.INTEIRO, L.REAL, L.TEXTO_KW, L.LOGICO}
LITERAIS = {L.INT_LIT, L.REAL_LIT, L.TEXTO_LIT, L.VERDADE, L.MENTIRA}
ARITMETICOS = {L.MAIS, L.MENOS, L.VEZES, L.BARRA, L.POTENCIA}

# Operadores de dois símbolos de outras linguagens, escritos colados, e a forma da Quipo.
# ('<>' já é erro léxico; '/=' '=>' '=<' chegam aqui como dois tokens válidos.)
PARES = {"/=": "use ~= para diferente", "=>": "use >=", "=<": "use <="}

# Tokens que continuam um cabeçalho ou uma condição: se vierem no começo da linha
# seguinte, o cabeçalho foi quebrado em duas linhas.
CONTINUACAO = {L.USA, L.DA, L.EXIGE, L.GARANTE, L.PULANDO, L.ATE, L.EM, L.VIRGULA,
               L.OP_E, L.OP_OU} | COMPARACOES | (ARITMETICOS - {L.MENOS})

FORMA_TIPO = "o tipo com faixa se escreve: tipo NOME é inteiro A até B (ou real A até B)"

# Cabeçalhos que abrem um bloco << >> (a forma de cada um, para as dicas).
CABECALHOS = {
    L.QUANDO: "quando CONDIÇÃO << ... >>",
    L.DURANTE: "durante CONDIÇÃO << ... >>",
    L.CONTE: "conte i em INÍCIO até FIM << ... >>",
    L.RECEITA: "receita NOME usa PARÂMETROS dá TIPO << ... >>",
    L.CONFORME: "conforme EXPRESSÃO << sendo ... << ... >> >>",
    L.SENDO: "sendo VALORES << ... >>",
    L.FICHA: "ficha NOME << campos >>",
}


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
    linha = sentenca_ate(fluxo, tok)      # tokens da sentença antes de 'tok'

    # declarações que só existem no nível do arquivo
    aberto = bloco_aberto(fluxo, tok)
    if tok.type in (L.RECEITA, L.FICHA, L.TIPO) and aberto is not None:
        return (f"'{texto}' só pode ser declarada no nível do arquivo, fora de qualquer << >> "
                f"(o bloco aberto com '<<' na linha {aberto} ainda não foi fechado)")
    # palavra reservada usada como nome
    if tok.type == L.EH and eh(anterior, L.USA):
        return "falta o nome do parâmetro depois de 'usa' (escreva usa nome é TIPO)"
    # quando x é 5
    if tok.type == L.EH and eh(anterior, L.ID) and linha and linha[0].type in (L.QUANDO, L.DURANTE, L.BASTA):
        return f"'é' declara, não compara; para comparar use =: {anterior.text} = ..."
    if tok.type == L.EH and palavra_reservada(anterior):
        return f"'{anterior.text}' é palavra reservada e não pode ser usada como nome"
    if palavra_reservada(tok) and eh(seguinte, L.EH):
        return f"'{texto}' é palavra reservada e não pode ser usada como nome"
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
                    f"receita {nome} usa NOME é TIPO, NOME é TIPO dá TIPO << ... >>")
        partes = {t.type for t in linha}
        if tok.type == L.USA and L.USA in partes and not partes & {L.DA, L.EXIGE, L.GARANTE}:
            return "os parâmetros vêm num só 'usa', separados por vírgula: usa a é inteiro, b é inteiro"
        depois = {L.USA: {L.USA, L.DA, L.EXIGE, L.GARANTE}, L.DA: {L.DA, L.EXIGE, L.GARANTE},
                  L.EXIGE: {L.EXIGE, L.GARANTE}, L.GARANTE: {L.GARANTE}}
        if tok.type in depois and partes & depois[tok.type]:
            return (f"a ordem do cabeçalho é: receita {nome} usa PARÂMETROS dá TIPO exige CONDIÇÃO "
                    f"garante CONDIÇÃO << ... >> (cada parte é opcional, mas vem nessa ordem)")
    # /= => =< (dois símbolos colados de outras linguagens)
    if colado(anterior, tok) and anterior.text + texto in PARES:
        par = anterior.text + texto
        return f"'{par}' não existe na Quipo; {PARES[par]}"
    # x é inteiro = 5
    if tok.type == L.IGUAL and declaracao_sem_valor(linha):
        valor = seguinte.text if seguinte is not None and seguinte.type in LITERAIS | {L.ID} else "..."
        return f"o valor inicial usa vale, não '=': escreva {texto_de(linha)} vale {valor}"
    # x = 5
    if tok.type == L.IGUAL and anterior is not None and anterior.type in (L.ID, L.FCOL, L.INT_LIT) \
            and inicio_da_linha_ate(fluxo, anterior):
        return "'=' só compara; a atribuição é feita com recebe (x recebe 5)"
    # quando x > 0 (NL) mostre[x] : o bloco não foi aberto
    cab = cabecalho_sem_bloco(parser, fluxo, tok, anterior)
    if cab is not None and tok.type in CONTINUACAO:
        return (f"o cabeçalho fica numa linha só (não há continuação de linha): "
                f"junte o '{texto}' à linha {cab.line}")
    if cab is not None:
        forma = CABECALHOS.get(cab.type, "contrario << ... >>")
        return (f"falta o '<<' que abre o bloco ({forma}); o cabeçalho está na linha "
                f"{cab.line}, e o '<<' pode ficar nela ou na linha seguinte")
    # palavras de outras linguagens (if, else, while, return, print...) e e/ou/não soltos
    for t in (tok, anterior):
        if eh(t, L.ID) and normaliza(t.text) in SUGESTAO_PALAVRA \
                and (normaliza(t.text) in LOGICOS_POR_EXTENSO or not declarado_antes(fluxo, t)):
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
    # quando x > 0:  (o ':' do Python)
    if tok.type == L.NL and eh(anterior, L.DOIS_PONTOS) and linha and linha[0].type in CABECALHOS:
        return f"o ':' não abre bloco na Quipo; use << e >>: {CABECALHOS[linha[0].type]}"
    # tipo Nota é real (sem a faixa)
    if tok.type == L.NL and linha and linha[0].type == L.TIPO:
        return FORMA_TIPO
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
    dica = dica_de_tipo(fluxo, tok, anterior, seguinte, linha) or dica_de_escrita(tok, anterior, seguinte, linha)
    if dica:
        return dica
    # só quando o erro é mesmo nesta palavra (e não numa decisão que o parser tomou antes dela)
    if palavra_reservada(tok) and parser.getCurrentToken() is tok and espera(parser, L.ID):
        return f"'{texto}' é palavra reservada e não pode ser usada como nome"
    return f"'{texto}' inesperado"


def dica_de_tipo(fluxo, tok, anterior, seguinte, linha):
    """Erros na escrita de uma declaração: fileira, tipo com faixa, 'é' e 'vale'."""
    tipos = [t.type for t in linha]
    if tok.type == L.FILEIRA and eh(anterior, L.DE):
        return "não há fileira de fileira: o elemento é tipo básico, tipo com faixa ou ficha"
    if tok.type == L.FILEIRA and eh(anterior, L.DA):
        return "uma receita devolve tipo básico ou com faixa (não se devolve fileira nem ficha)"
    # tipo Nota é real de 0 até 10 (forma antiga, com 'de')
    if tok.type == L.DE and tipos[:1] == [L.TIPO]:
        return (f"o tipo com faixa não leva 'de': escreva {texto_de(linha)} {resto_da_linha(fluxo, tok)} "
                f"(o 'de' só aparece em fileira)")
    if tipos[:1] == [L.TIPO]:
        return FORMA_TIPO
    # receita dá inteiro (sem o nome)
    if eh(anterior, L.RECEITA) and tok.type != L.ID:
        return "falta o nome da receita: receita NOME usa PARÂMETROS dá TIPO << ... >>"
    # x é vale 3 (sem o tipo)
    if eh(anterior, L.EH) and tok.type in (L.VALE, L.FIXO):
        nome = linha[0].text if linha and linha[0].type == L.ID else "x"
        return f"falta o tipo depois do 'é': escreva {nome} é TIPO {tok.text} ..."
    if tok.type == L.DE and L.FILEIRA in tipos and L.ATE not in tipos[tipos.index(L.FILEIRA):] \
            and not eh(anterior, L.FILEIRA):       # fileira 10 de real
        return "a fileira se escreve: fileira INÍCIO até FIM de TIPO (por exemplo, fileira 1 até 10 de real)"
    if eh(anterior, L.FILEIRA):
        if tok.type == L.DE:               # x é fileira de real (sem faixa) fora de parâmetro
            return ("fileira sem faixa (fileira de TIPO) só existe em parâmetro de receita; "
                    "aqui escreva fileira INÍCIO até FIM de TIPO")
        if tok.type not in COMECO_DE_EXPRESSAO:
            return "a fileira se escreve: fileira INÍCIO até FIM de TIPO"
    # x é fileira 1 até 10 real
    if (tok.type in TIPOS_BASICOS or tok.type == L.ID) and L.FILEIRA in tipos and L.ATE in tipos \
            and L.DE not in tipos[tipos.index(L.FILEIRA):] and anterior.type in FIM_DE_EXPRESSAO:
        return f"falta o 'de' antes do tipo do elemento: fileira INÍCIO até FIM de {tok.text}"
    if eh(anterior, L.ID) and inicio_da_linha(fluxo, anterior):
        nome = anterior.text
        if tok.type == L.VALE:             # x vale 3
            return (f"'vale' só aparece na declaração ({nome} é TIPO vale ...); "
                    f"para mudar o valor use {nome} recebe ...")
        if tok.type in TIPOS_BASICOS | {L.FILEIRA}:
            sem_eh = sem_eh_colado(nome)
            if sem_eh:                     # xé inteiro
                return f"falta espaço antes do 'é': escreva {sem_eh} é {tok.text} ..."
            return f"falta o 'é': escreva {nome} é {tok.text} ..."
    # x é inteiro 3
    valor = valor_literal(tok, seguinte)
    if valor is not None and declaracao_sem_valor(linha):
        return f"para dar valor inicial use vale: escreva {texto_de(linha)} vale {valor}"
    return None


def dica_de_escrita(tok, anterior, seguinte, linha):
    """Índices, números e blocos escritos como em outras linguagens."""
    tipos = [t.type for t in linha]
    # v@i+1 recebe 2 (no começo da sentença; numa expressão, v@i + 1 é válido e vale (v@i) + 1)
    if tok.type in ARITMETICOS and len(linha) >= 3 and tipos[1] == L.ARROBA and L.RECEBE not in tipos \
            and tipos[-2:] in ([L.ARROBA, L.ID], [L.ARROBA, L.INT_LIT]):
        resto = seguinte.text if seguinte is not None and seguinte.type in (L.ID, L.INT_LIT) else "..."
        return (f"índice calculado vai entre parênteses: escreva "
                f"{linha[0].text}@({anterior.text} {tok.text} {resto}) recebe ...")
    # x += 1, x++ (no começo da sentença)
    if tok.type in ARITMETICOS and len(linha) == 1 and linha[0].type == L.ID \
            and seguinte is not None and colado(tok, seguinte) and seguinte.text in ("=", tok.text):
        x = linha[0].text
        conta = f"{tok.text} 1" if seguinte.text == tok.text else f"{tok.text} ..."
        return f"'{tok.text}{seguinte.text}' não existe na Quipo; escreva {x} recebe {x} {conta}"
    # 3,14
    if tok.type == L.VIRGULA and eh(anterior, L.INT_LIT) and eh(seguinte, L.INT_LIT) \
            and {L.VALE, L.FIXO, L.RECEBE} & set(tipos):
        return f"o real usa ponto, não vírgula: escreva {anterior.text}.{seguinte.text}"
    # a = .não. b
    if tok.type == L.OP_NAO and anterior is not None and anterior.type in COMPARACOES:
        return "depois de uma comparação, a negação precisa de parênteses: a = (.não. b)"
    # contrario mostre[x]
    if eh(anterior, L.CONTRARIO) and tok.type not in (L.ABRE, L.QUANDO):
        return "depois de 'contrario' vem o bloco ou outro quando: contrario << ... >> ou contrario quando CONDIÇÃO << ... >>"
    # quando x > 0 mostre[x]  /  quando x > 0 entao << ... >>
    if linha and linha[0].type in (L.QUANDO, L.DURANTE, L.CONTE) and len(linha) > 1 \
            and (L.ATE in tipos or linha[0].type != L.CONTE) \
            and anterior.type in FIM_DE_EXPRESSAO and (eh(tok, L.ID) or palavra_reservada(tok)):
        forma = CABECALHOS[linha[0].type]
        if eh(seguinte, L.ABRE):
            return f"'{tok.text}' não existe na Quipo: depois do cabeçalho vem direto o '<<' ({forma})"
        return f"falta '<<' depois do cabeçalho: {forma}"
    return None


# ------------------------------------------------------------- auxiliares

def eh(tok, tipo):
    return tok is not None and tok.type == tipo


def palavra_reservada(tok):
    return tok is not None and tok.type not in (L.ID, Token.EOF) and tok.text.isalpha()


def espera(parser, tipo):
    """O parser aceitaria um token desse tipo no ponto do erro?"""
    try:
        return tipo in parser.getExpectedTokens()
    except Exception:
        return False


def colado(a, b):
    """Os dois tokens estão escritos um logo depois do outro, sem espaço?"""
    return a is not None and b is not None and a.stop + 1 == b.start


def bloco_aberto(fluxo, tok):
    """Linha do '<<' mais interno ainda aberto antes de 'tok' (ou None)."""
    abertos = []
    for k in range(tok.tokenIndex):
        t = fluxo.get(k)
        if t.type == L.ABRE:
            abertos.append(t.line)
        elif t.type == L.FECHA and abertos:
            abertos.pop()
    return abertos[-1] if abertos else None


def cabecalho_sem_bloco(parser, fluxo, tok, anterior):
    """O erro vem logo depois de um cabeçalho (quando, durante, conte, receita...) que
    terminou na linha anterior sem '<<'? Devolve o primeiro token do cabeçalho.

    Na Quipo o '<<' pode ficar na linha seguinte ao cabeçalho; o erro é ele faltar."""
    if not eh(anterior, L.NL) or tok.type == L.ABRE or not espera(parser, L.ABRE):
        return None
    k = anterior.tokenIndex - 1
    if k < 0:
        return None
    cab = sentenca_ate(fluxo, fluxo.get(k)) + [fluxo.get(k)]
    if cab[0].type in CABECALHOS:
        return cab[0]
    if cab[-1].type == L.CONTRARIO:
        return cab[-1]
    return None


def declarado_antes(fluxo, tok):
    """O nome já apareceu antes como 'nome é ...'? (então é um nome do programa, não um engano)"""
    alvo = normaliza(tok.text)
    for k in range(tok.tokenIndex - 1):
        a = fluxo.get(k)
        if a.type == L.ID and normaliza(a.text) == alvo and fluxo.get(k + 1).type == L.EH:
            return True
    return False


def declaracao_sem_valor(linha):
    """A sentença até aqui é 'nome é TIPO' (sem fileira, sem 'vale' nem 'fixo em')?"""
    tipos = [t.type for t in linha]
    return (len(linha) >= 3 and tipos[0] == L.ID and tipos[1] == L.EH
            and not {L.VALE, L.FIXO, L.RECEBE, L.FILEIRA} & set(tipos))


def valor_literal(tok, seguinte):
    """Texto do literal que começa em 'tok' (3, -3, "a", verdade), ou None."""
    if tok.type in LITERAIS:
        return tok.text
    if tok.type == L.MENOS and seguinte is not None and seguinte.type in (L.INT_LIT, L.REAL_LIT):
        return "-" + seguinte.text
    return None


def sem_eh_colado(nome):
    """'xé' ou 'xeh' (o 'é' colado no nome): devolve 'x'; senão None."""
    for fim in ("é", "eh"):
        if nome.lower().endswith(fim) and len(nome) > len(fim):
            return nome[:-len(fim)]
    return None


def trecho(primeiro, ultimo):
    """O texto do programa do token 'primeiro' até o 'ultimo', como foi escrito."""
    return primeiro.getInputStream().getText(primeiro.start, ultimo.stop)


def texto_de(linha):
    return trecho(linha[0], linha[-1]) if linha else ""


def resto_da_linha(fluxo, tok):
    """Texto da sentença depois de 'tok' (sem ele), até o fim da linha."""
    k = tok.tokenIndex + 1
    fim = k
    while fim < len(fluxo.tokens) and fluxo.get(fim).type not in (L.NL, Token.EOF):
        fim += 1
    return trecho(fluxo.get(k), fluxo.get(fim - 1)) if fim > k else ""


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
