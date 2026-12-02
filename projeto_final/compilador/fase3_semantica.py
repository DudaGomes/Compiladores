"""Quipo — análise semântica (regras S1 a S31 de docs/regras.md).

Percorre a árvore sintática do ANTLR uma vez, de cima para baixo, e
  * confere escopo, tipos e todas as regras da especificação que a gramática
    não expressa (cada regra aparece no código como "Regra Sxx" na docstring
    do método que a verifica, ou como "# Sxx" na linha exata;
    grep -nw S12 fase3_semantica.py acha a S12);
  * calcula as expressões estáticas (conceito do Ada) e acusa na compilação
    estouro, divisão por zero e valores ou índices fora da faixa;
  * anota os nós da árvore (ctx.t, ctx.est, ctx.sim, ...) para a geração de
    código, que só roda se não houver erro.
"""
import math

from antlr4 import ParserRuleContext
from antlr4.tree.Tree import TerminalNode

from QuipoParser import QuipoParser as P
from tipos import (ERRO, INT_MAX, INT_MIN, INTEIRO, LOGICO, REAL, TEXTO, Faixa, Ficha, Fileira, Receita,
                   Simbolo, base, celulas, eh_escalar, eh_numerico, mesmo_tipo, normaliza, valor_texto)

# Maior número de valores numa fileira (ou ficha). Acima disso, a memória não cabe no
# executável (o ligador falha) ou não há memória para ela: é melhor recusar na compilação.
MAIOR_FILEIRA = 100_000_000

NATIVAS = {
    "mostre", "exiba", "pegue_inteiro", "pegue_real", "pegue_texto", "acabou",
    "soma_de", "produto_de", "maior_de", "menor_de", "media_de",
    "tamanho", "primeiro_indice", "ultimo_indice", "raiz", "absoluto", "inteiro_de", "arredonde",
}
REDUCOES = {"soma_de", "produto_de", "maior_de", "menor_de", "media_de"}

# Nomes de outras linguagens (já normalizados) e a forma da Quipo. A dica só é dada
# quando o nome NÃO foi declarado: 'soma', 'media' ou 'print' continuam livres
# para serem nomes do programa.
DICA_VALOR = {"true": "verdade", "false": "mentira", "verdadeiro": "verdade", "falso": "mentira"}
DICA_TIPO = {"int": "inteiro", "integer": "inteiro", "float": "real", "double": "real",
             "string": "texto", "str": "texto", "char": "texto", "bool": "lógico",
             "boolean": "lógico", "logical": "lógico"}
LEITURA = "pegue_inteiro[], pegue_real[] ou pegue_texto[]"
DICA_CHAMADA = {
    "print": "mostre[...]", "printf": "mostre[...]", "println": "mostre[...]",
    "escreva": "mostre[...]", "imprima": "mostre[...]", "write": "mostre[...]",
    "writeln": "mostre[...]", "leia": LEITURA, "input": LEITURA, "scanf": LEITURA,
    "read": LEITURA, "readln": LEITURA,
    "comprimento": "tamanho[...]", "len": "tamanho[...]", "length": "tamanho[...]",
    "size": "tamanho[...]",
    "soma": "soma_de[...]", "sum": "soma_de[...]", "produto": "produto_de[...]",
    "media": "media_de[...]", "avg": "media_de[...]", "mean": "media_de[...]",
    "maior": "maior_de[...]", "max": "maior_de[...]", "menor": "menor_de[...]",
    "min": "menor_de[...]", "sqrt": "raiz[...]", "abs": "absoluto[...]",
    "int": "inteiro_de[...] (descarta a parte decimal) ou arredonde[...]",
    "round": "arredonde[...]", "trunc": "inteiro_de[...]",
}


class ErroEstatico(Exception):
    pass


def mesmo_nome(novo, antigo):
    """Complemento da mensagem de nome repetido quando a grafia é diferente (N e n)."""
    if novo == antigo:
        return ""
    return f" (maiúsculas e acentos não contam: '{novo}' e '{antigo}' são o mesmo nome)"


def abreviado(numero):
    """Literal muito longo é abreviado na mensagem (não despeja milhares de dígitos)."""
    return numero if len(numero) <= 30 else numero[:20] + "..."


# ---------------------------------------------------------------- utilidades da árvore

def regras(ctx):
    return [c for c in (ctx.children or []) if isinstance(c, ParserRuleContext)]


def tokens(ctx):
    return [c.symbol for c in (ctx.children or []) if isinstance(c, TerminalNode)]


def depois_de(ctx, tipo_token):
    """O nó que vem logo depois do token dado (ex.: a expressão após 'exige')."""
    filhos = ctx.children or []
    for i, c in enumerate(filhos):
        if isinstance(c, TerminalNode) and c.symbol.type == tipo_token:
            return filhos[i + 1] if i + 1 < len(filhos) else None
    return None


def tem_token(ctx, tipo_token):
    return any(t.type == tipo_token for t in tokens(ctx))


def posfixa_sozinha(expr):
    """Se a expressão é só uma posfixa (nome com seletores), devolve-a; senão None."""
    c = expr
    while not isinstance(c, P.PosfixaContext):
        filhos = regras(c)
        if len(filhos) != 1 or tokens(c):
            return None
        c = filhos[0]
    return c


def texto_literal(tok_texto):
    s = tok_texto[1:-1]
    out, i = [], 0
    while i < len(s):
        if s[i] == "\\":
            out.append({"n": "\n", "t": "\t", '"': '"', "\\": "\\"}[s[i + 1]])
            i += 2
        else:
            out.append(s[i])
            i += 1
    return "".join(out)


# ---------------------------------------------------------------- aritmética estática

def confere_int(v):
    """Regra S16: estouro de inteiro numa expressão estática é erro de compilação."""
    if v < INT_MIN or v > INT_MAX:
        raise ErroEstatico("estouro de inteiro")
    return v


def quociente(a, b):
    """Regras S14 e S16: quociente trunca em direção a zero; divisor zero é erro."""
    if b == 0:
        raise ErroEstatico("divisão por zero")
    q = abs(a) // abs(b)
    return confere_int(q if (a >= 0) == (b > 0) else -q)


def resto(a, b):
    """Regras S14 e S16: o resto tem o sinal do dividendo; divisor zero é erro."""
    if b == 0:
        raise ErroEstatico("divisão por zero")
    return a - b * (abs(a) // abs(b) * (1 if (a >= 0) == (b > 0) else -1))


def potencia(a, b, inteiro):
    """Regras S14 e S16: potência estática, com as verificações da execução."""
    if inteiro:
        if b < 0:
            raise ErroEstatico("expoente inteiro negativo")
        if abs(a) >= 2 and b > 32:
            raise ErroEstatico("estouro de inteiro")
        return confere_int(a ** b)
    a, b = float(a), float(b)
    if a < 0 and b != math.floor(b):
        raise ErroEstatico("potência real inválida")
    if a == 0 and b < 0:
        raise ErroEstatico("divisão por zero")
    return math.pow(a, b)


# ---------------------------------------------------------------- analisador

class Analisador:
    def __init__(self):
        self.erros = []
        self.escopos = [{}]           # escopos[0] é o global
        self.tipos = {}               # tipos com faixa e fichas
        self.receita = None           # receita em análise
        self.lacos = 0                # profundidade de laços (para basta)
        self.em_garante = False
        # Itens do nível do arquivo e a linha em que são declarados. Só servem para as
        # mensagens: dizer "usado antes de ser declarado (linha N)" em vez de "não declarado".
        self.receitas_futuras = set()
        self.globais_futuras = {}     # variáveis e constantes globais
        self.tipos_futuros = {}       # tipos com faixa e fichas

    # ------------------------------------------------------------ erros

    def erro(self, linha, msg):
        self.erros.append((linha, f"Erro semântico na linha {linha}: {msg}"))

    def nao_declarado(self, nome, linha):
        """Mensagem para um nome de valor que não está visível (Regra S1)."""
        n = normaliza(nome)
        depois = self.globais_futuras.get(n)
        if depois is not None and depois > linha:
            msg = f"'{nome}' é usado antes de ser declarado (linha {depois})"
            if self.receita is not None:
                msg += "; uma receita só enxerga as globais declaradas antes dela"
            return msg
        if n in DICA_VALOR:
            return f"'{nome}' não foi declarado; na Quipo use {DICA_VALOR[n]}"
        return f"'{nome}' não foi declarado"

    # ------------------------------------------------------------ escopo

    def procura(self, nome):
        """Regras S1 e S3: procura o nome (sem acento e sem maiúscula) do escopo atual até o global."""
        n = normaliza(nome)
        for esc in reversed(self.escopos):
            if n in esc:
                return esc[n]
        return None

    def declara(self, sim, linha):
        """Regras S2, S3 e S4: registra o nome no escopo atual, se for permitido."""
        n = normaliza(sim.nome)
        if n in NATIVAS:                                                  # S3
            self.erro(linha, f"'{sim.nome}' é nome de função nativa e não pode ser declarado")
            return False
        if len(self.escopos) == 1:
            if n in self.escopos[0]:
                outro = self.escopos[0][n]
                self.erro(linha, f"'{sim.nome}' já foi declarado na linha {outro.linha}"
                                 f"{mesmo_nome(sim.nome, outro.nome)}")
                return False
        else:
            for esc in self.escopos[1:]:                                  # S4
                if n in esc:
                    self.erro(linha, f"'{sim.nome}' já foi declarado na linha {esc[n].linha}; "
                                     "uma local não pode repetir outra local ou parâmetro visível"
                                     f"{mesmo_nome(sim.nome, esc[n].nome)}")
                    return False
        sim.glob = len(self.escopos) == 1 and not isinstance(sim, Receita)
        self.escopos[-1][n] = sim
        return True

    # ------------------------------------------------------------ programa

    def programa(self, ctx):
        """Regra S5: tipos, fichas e receitas só aparecem como item do arquivo (a gramática
        garante); aqui cada item é analisado na ordem do texto (Regra S1)."""
        for item in ctx.item():
            r, d = item.declReceita(), item.sentenca() and item.sentenca().declaracao()
            if r is not None:
                self.receitas_futuras.add(normaliza(r.ID().getText()))
            for decl, onde in ((item.declTipo(), self.tipos_futuros), (item.declFicha(), self.tipos_futuros),
                               (d, self.globais_futuras)):
                if decl:
                    onde.setdefault(normaliza(decl.ID().getText()), decl.start.line)
        for item in ctx.item():
            filho = regras(item)[0]
            if isinstance(filho, P.DeclTipoContext):
                self.decl_tipo(filho)
            elif isinstance(filho, P.DeclFichaContext):
                self.decl_ficha(filho)
            elif isinstance(filho, P.DeclReceitaContext):
                self.decl_receita(filho)
            else:
                self.sentenca(filho)

    # ------------------------------------------------------------ tipos

    def estatico(self, expr, msg_contexto, esperado=INTEIRO):
        """Regra S15: analisa uma expressão que precisa ser estática do tipo esperado."""
        t = self.expr(expr)
        if t is ERRO:
            return None
        if expr.est is None:
            self.erro(expr.start.line, f"{msg_contexto} precisa ser estático (literais, constantes e contas)")
            return None
        if esperado is INTEIRO and base(t) is not INTEIRO:
            self.erro(expr.start.line, f"{msg_contexto} precisa ser inteiro")
            return None
        if esperado is REAL:
            if not eh_numerico(t):
                self.erro(expr.start.line, f"{msg_contexto} precisa ser numérico")
                return None
            return float(expr.est)
        return expr.est

    def decl_tipo(self, ctx):
        """Regra S15 (limites estáticos): tipo Nome é inteiro|real A até B, com A <= B."""
        nome = ctx.ID().getText()
        linha = ctx.start.line
        b = INTEIRO if ctx.INTEIRO() is not None else REAL
        lo = self.estatico(ctx.expr(0), "o limite do tipo", b)
        hi = self.estatico(ctx.expr(1), "o limite do tipo", b)
        if lo is not None and hi is not None and lo > hi:
            self.erro(linha, f"faixa vazia: {valor_texto(lo)} é maior que {valor_texto(hi)}")
        self.registra_tipo(nome, Faixa(nome, b, lo if lo is not None else 0, hi if hi is not None else 0), linha)

    def registra_tipo(self, nome, t, linha):
        """Regra S2: tipos com faixa e fichas têm um espaço de nomes próprio."""
        n = normaliza(nome)
        if n in self.tipos:
            self.erro(linha, f"o tipo '{nome}' já foi declarado{mesmo_nome(nome, self.tipos[n].nome)}")
        self.tipos[n] = t
        return t

    def tipo_base(self, ctx):
        """Regra S1: um tipo com faixa ou ficha só é usado depois de declarado."""
        if ctx.INTEIRO():
            return INTEIRO
        if ctx.REAL():
            return REAL
        if ctx.TEXTO_KW():
            return TEXTO
        if ctx.LOGICO():
            return LOGICO
        nome = ctx.ID().getText()
        n, linha = normaliza(nome), ctx.start.line
        t = self.tipos.get(n)
        if t is None:
            depois = self.tipos_futuros.get(n)
            if depois is not None and depois > linha:
                self.erro(linha, f"o tipo '{nome}' só é declarado na linha {depois} "
                                 "(tipos e fichas são declarados antes do uso)")
            elif n in DICA_TIPO:
                self.erro(linha, f"o tipo '{nome}' não foi declarado; na Quipo use {DICA_TIPO[n]}")
            else:
                self.erro(linha, f"o tipo '{nome}' não foi declarado")
            return ERRO
        return t

    def tipo(self, ctx):
        """Regras S15 e S20: fileira A até B de T, com A e B estáticos, A <= B e tamanho máximo."""
        if isinstance(ctx, P.TipoSimplesContext):
            return self.tipo_base(ctx.tipoBase())
        lo = self.estatico(ctx.expr(0), "o limite da fileira")
        hi = self.estatico(ctx.expr(1), "o limite da fileira")
        elem = self.tipo_base(ctx.tipoBase())
        if lo is None or hi is None or elem is ERRO:
            return ERRO
        if lo > hi:
            self.erro(ctx.start.line, f"faixa da fileira vazia: {lo} é maior que {hi}")
            return ERRO
        t = Fileira(elem, lo, hi)
        if celulas(t) > MAIOR_FILEIRA:
            n = hi - lo + 1
            cada = f" de {celulas(elem)} valores cada" if celulas(elem) > 1 else ""
            self.erro(ctx.start.line, f"fileira grande demais ({n} posições{cada}; o máximo é {MAIOR_FILEIRA})")
            return ERRO
        return t

    def decl_ficha(self, ctx):
        """Regras S2 (campos com nomes distintos), S13 (não há ficha dentro de ficha) e S20."""
        nome = ctx.ID().getText()
        f = Ficha(nome)
        for i, campo in enumerate(ctx.campo()):
            cn = campo.ID().getText()
            linha = campo.start.line
            if self.contem_a_si_mesma(campo.tipo(), nome):
                self.erro(linha, f"não há ficha dentro de ficha (o campo '{cn}' é da própria ficha '{nome}')")
                f.campos[normaliza(cn)] = (cn, ERRO, i)
                continue
            t = self.tipo(campo.tipo())
            if isinstance(t, Ficha) or (isinstance(t, Fileira) and isinstance(t.elem, Ficha)):
                self.erro(linha, "não há ficha dentro de ficha")
                t = ERRO
            if normaliza(cn) in f.campos:
                self.erro(linha, f"o campo '{cn}' aparece duas vezes na ficha '{nome}'")
            f.campos[normaliza(cn)] = (cn, t, i)
        if celulas(f) > MAIOR_FILEIRA:
            self.erro(ctx.start.line, f"ficha '{nome}' grande demais ({celulas(f)} valores; o máximo é {MAIOR_FILEIRA})")
        ctx.ficha = self.registra_tipo(nome, f, ctx.start.line)

    @staticmethod
    def contem_a_si_mesma(tipo_ctx, nome_ficha):
        """Regra S13: o campo é da própria ficha (ou fileira dela)? A ficha ainda não está em self.tipos,
        e sem este teste a mensagem seria um enganoso "o tipo não foi declarado"."""
        base_ctx = tipo_ctx.tipoBase()
        return base_ctx.ID() is not None and normaliza(base_ctx.ID().getText()) == normaliza(nome_ficha)

    # ------------------------------------------------------------ receitas

    def decl_receita(self, ctx):
        """Regras S29 e S30: cabeçalho e corpo de uma receita (parâmetros, dá, exige, garante)."""
        nome = ctx.ID().getText()
        linha = ctx.start.line
        rec = Receita(nome, linha)
        ctx.rec = rec
        self.escopos.append({})
        for p in ctx.param():
            pn = p.ID().getText()
            if p.FILEIRA() is not None:
                elem = self.tipo_base(p.tipoBase())
                t = ERRO if elem is ERRO else Fileira(elem)
            else:
                t = self.tipo(p.tipo())
            sim = Simbolo(pn, t, "param", p.start.line, muda=p.MUDA() is not None)
            p.sim = sim
            self.declara(sim, p.start.line)
            rec.params.append(sim)
        if ctx.tipoBase() is not None:
            t = self.tipo_base(ctx.tipoBase())
            if isinstance(t, Ficha):                                      # S29
                self.erro(linha, "uma receita devolve tipo básico ou com faixa, não ficha")
                t = ERRO
            rec.retorno = t
        # S1: a receita fica visível (para recursão) antes do corpo
        self.escopos.pop()
        self.declara(rec, linha)
        self.escopos.append({normaliza(s.nome): s for s in rec.params})

        anterior, lacos = self.receita, self.lacos
        self.receita, self.lacos = rec, 0
        exige = depois_de(ctx, P.EXIGE)
        if exige is not None:
            self.condicao(exige, "a exigência")
        garante = depois_de(ctx, P.GARANTE)
        if garante is not None:
            if rec.retorno is None:
                self.erro(linha, "garante só existe em receita com dá")
            else:
                self.em_garante = True
                self.condicao(garante, "a garantia")
                self.em_garante = False
        self.bloco(ctx.bloco())
        if rec.retorno is not None and not rec.tem_devolva:
            self.erro(linha, f"a receita '{nome}' tem dá mas nenhum devolva")
        self.receita, self.lacos = anterior, lacos
        self.escopos.pop()

    # ------------------------------------------------------------ sentenças

    def bloco(self, ctx, extra=None):
        """Regra S4: cada bloco << >> abre um escopo; 'extra' é a variável do conte."""
        self.escopos.append({})
        if extra is not None:
            sim, linha = extra
            self.declara(sim, linha)
        for s in ctx.sentenca():
            self.sentenca(s)
        self.escopos.pop()

    def sentenca(self, ctx):
        s = regras(ctx)[0]
        metodo = {
            P.DeclaracaoContext: self.declaracao,
            P.AtribuicaoContext: self.atribuicao,
            P.ChamadaContext: lambda c: self.chamada(c, em_expr=False),
            P.CondicionalContext: self.condicional,
            P.ConformeContext: self.conforme,
            P.DuranteContext: self.durante,
            P.ConteContext: self.conte,
            P.InterrupcaoContext: self.interrupcao,
            P.RetornoContext: self.retorno,
        }[type(s)]
        metodo(s)

    def declaracao(self, ctx):
        """Regras S1 a S4 (o nome), S18 (vale e fixo em) e S6/S17 (o valor inicial)."""
        nome = ctx.ID().getText()
        linha = ctx.start.line
        t = self.tipo(ctx.tipo())
        est = None
        tipo_sim = "var"
        init = ctx.expr()
        if init is not None:
            if not eh_escalar(t) and t is not ERRO:                       # S18
                self.erro(linha, "vale e fixo em só valem para tipo básico ou com faixa; "
                                 "fileiras e fichas começam com o valor inicial de cada elemento")
                self.expr(init)
            elif ctx.FIXO() is not None:
                tipo_sim = "const"
                te = self.expr(init)
                if te is not ERRO and init.est is None:                   # S15
                    self.erro(linha, "fixo em precisa de expressão estática (literais, constantes e contas)")
                elif te is not ERRO and t is not ERRO \
                        and self.compativel(t, te, init, linha, (f"a constante '{nome}'", "o valor")):
                    est = float(init.est) if base(t) is REAL else init.est
                if est is None:
                    # constante sem valor válido: o tipo ERRO não deixa os usos dela gerarem
                    # erros em cascata (num limite de fileira, numa conta...)
                    t = ERRO
            else:
                te = self.expr(init)
                self.compativel(t, te, init, linha, (f"'{nome}'", "o valor"))
        sim = Simbolo(nome, t, tipo_sim, linha, est=est)
        ctx.sim = sim
        self.declara(sim, linha)

    def compativel(self, destino, origem, expr, linha, quem=None):
        """Regras S6, S11 e S17: um valor do tipo origem pode ser guardado em destino?

        'quem' diz o que recebe o valor e o que é o valor, para a mensagem:
        ("'x'", "o valor") dá "'x' é inteiro, mas o valor é texto"."""
        if destino is ERRO or origem is ERRO:
            return False
        if isinstance(destino, Fileira):                                  # S11
            self.erro(linha, "fileiras não são atribuídas inteiras; copie posição por posição")
            return False
        if isinstance(destino, Ficha):
            if origem is destino:
                return True
            self.erro(linha, f"esperada uma ficha '{destino.nome}', veio {self.desc(origem)}")
            return False
        bd, bo = base(destino), base(origem)
        if not eh_escalar(origem):
            self.tipo_errado(linha, destino, origem, quem)
            return False
        if bd is bo or (bd is REAL and bo is INTEIRO):
            if isinstance(destino, Faixa) and expr is not None and expr.est is not None:
                v = expr.est
                if not (destino.lo <= v <= destino.hi):
                    self.erro(linha, f"valor {valor_texto(float(v) if bd is REAL else v)} fora da faixa "
                                     f"{valor_texto(destino.lo)} até {valor_texto(destino.hi)} do tipo '{destino.nome}'")
                    return False
            return True
        if bd is INTEIRO and bo is REAL:                                  # S6
            self.erro(linha, "um real não vira inteiro sozinho; use inteiro_de[...] ou arredonde[...]")
        else:
            self.tipo_errado(linha, destino, origem, quem)
        return False

    def tipo_errado(self, linha, destino, origem, quem):
        if quem is None:
            self.erro(linha, f"esperado {self.desc(destino)}, veio {self.desc(origem)}")
        else:
            self.erro(linha, f"{quem[0]} é {self.desc(destino)}, mas {quem[1]} é {self.desc(origem)}")

    @staticmethod
    def desc(t):
        if isinstance(t, Faixa):
            return f"'{t.nome}' ({t.base.nome})"
        if isinstance(t, Ficha):
            return f"a ficha '{t.nome}'"
        if isinstance(t, Fileira):
            return f"uma {t!r}"
        return repr(t)

    def atribuicao(self, ctx):
        alvo = ctx.alvo()
        linha = ctx.start.line
        t = self.alvo(alvo)
        te = self.expr(ctx.expr())
        self.compativel(t, te, ctx.expr(), linha, (f"'{alvo.getText()}'", "o valor"))

    def alvo(self, ctx):
        """Regra S21: analisa o lado esquerdo do recebe e confere se ele pode ser alterado."""
        nome = ctx.ID().getText()
        linha = ctx.start.line
        sim = self.procura(nome)
        if sim is None:
            self.erro(linha, self.nao_declarado(nome, linha))
            return ERRO
        ctx.sim = sim
        if isinstance(sim, Receita):
            self.erro(linha, f"'{nome}' é receita, não variável")
            return ERRO
        if not self.pode_alterar(sim, linha):
            return ERRO
        t = self.seletores(sim.tipo, ctx.seletor(), nome, linha, alvo=True)
        ctx.t = t
        return t

    def pode_alterar(self, sim, linha, como="não pode receber atribuição"):
        """Regras S21 e S26: constante, variável do conte e parâmetro sem muda não mudam."""
        if sim.tipo_sim == "const":
            self.erro(linha, f"'{sim.nome}' é constante e {como}")
            return False
        if sim.tipo_sim == "conte":
            self.erro(linha, f"'{sim.nome}' é a variável do conte e {como}; para mexer no contador use durante")
            return False
        if sim.tipo_sim == "param" and not sim.muda:
            self.erro(linha, f"'{sim.nome}' é parâmetro só de leitura; declare-o com muda ou copie para uma local")
            return False
        return True

    def condicao(self, expr, oque="a condição"):
        """Regra S10: condições (quando, durante, basta quando, exige, garante) são lógicas."""
        t = self.expr(expr)
        if t is not ERRO and base(t) is not LOGICO:
            self.erro(expr.start.line, f"{oque} precisa ser lógica (um número não é verdadeiro nem falso)")

    def condicional(self, ctx):
        self.condicao(ctx.expr())
        blocos = ctx.bloco()
        self.bloco(blocos[0])
        outro = ctx.condicional()
        if outro is not None:
            self.condicional(outro)
        elif len(blocos) > 1:
            self.bloco(blocos[1])

    def durante(self, ctx):
        self.condicao(ctx.expr())
        self.lacos += 1
        self.bloco(ctx.bloco())
        self.lacos -= 1

    def conte(self, ctx):
        """Regra S22: início e fim inteiros, passo estático diferente de zero."""
        nome = ctx.ID().getText()
        linha = ctx.start.line
        exprs = ctx.expr()
        for e in exprs[:2]:
            t = self.expr(e)
            if t is not ERRO and base(t) is not INTEIRO:
                self.erro(e.start.line, "o início e o fim do conte precisam ser inteiros")
        passo = 1
        if len(exprs) == 3:
            passo = self.estatico(exprs[2], "o passo (pulando)")       # S15
            if passo == 0:
                self.erro(linha, "o passo (pulando) não pode ser zero")
            if passo is None or passo == 0:
                passo = 1
        ctx.passo = passo
        a, b = exprs[0].est, exprs[1].est
        if isinstance(a, int) and isinstance(b, int) and ((passo > 0 and a > b) or (passo < 0 and a < b)):
            dica = "; para contar para trás use pulando -1" if passo > 0 else ""
            self.erro(linha, f"este conte nunca executa ({a} até {b} com passo {passo}){dica}")
        sim = Simbolo(nome, INTEIRO, "conte", linha)
        ctx.sim = sim
        self.lacos += 1
        self.bloco(ctx.bloco(), extra=(sim, linha))
        self.lacos -= 1

    def conforme(self, ctx):
        """Regra S23: expressão inteira, sendo estáticos, sem repetição, cobrindo todos os valores."""
        linha = ctx.start.line
        t = self.expr(ctx.expr())
        if t is not ERRO and base(t) is not INTEIRO:
            self.erro(linha, "conforme escolhe por um valor inteiro")
            t = ERRO
        vistos = []           # (a, b, linha)
        ctx.intervalos = []
        for ramo in ctx.ramo():
            ints = []
            for op in ramo.opcao():
                es = op.expr()
                a = self.estatico(es[0], "o valor do sendo")             # S15
                b = self.estatico(es[1], "o valor do sendo") if len(es) > 1 else a
                if a is None or b is None:
                    continue
                if a > b:
                    self.erro(op.start.line, f"faixa vazia no sendo: {a} até {b}")
                    continue
                if isinstance(t, Faixa) and (a < t.lo or b > t.hi):
                    self.erro(op.start.line, f"o sendo {a}{'' if a == b else f' até {b}'} sai da faixa "
                                             f"{t.lo} até {t.hi} do tipo '{t.nome}'")
                for (x, y, ln) in vistos:
                    if a <= y and x <= b:
                        v = max(a, x)
                        self.erro(op.start.line, f"o valor {v} já aparece no sendo da linha {ln}")
                        break
                vistos.append((a, b, op.start.line))
                ints.append((a, b))
            ramo.intervalos = ints
            self.bloco(ramo.bloco())
        if ctx.CONTRARIO() is not None:
            self.bloco(ctx.bloco())
        elif t is not ERRO:
            cobre = False
            if isinstance(t, Faixa):
                prox = t.lo
                for (a, b, _) in sorted(vistos):
                    if a <= prox:
                        prox = max(prox, b + 1)
                cobre = prox > t.hi
            if not cobre:
                self.erro(linha, "conforme não cobre todos os valores; acrescente contrario")

    def interrupcao(self, ctx):
        """Regra S24: basta só dentro de durante ou conte (da própria receita)."""
        if self.lacos == 0:
            self.erro(ctx.start.line, "basta só pode aparecer dentro de durante ou conte")
        if ctx.expr() is not None:
            self.condicao(ctx.expr())

    def retorno(self, ctx):
        """Regra S29: devolva com valor em receita com dá, sozinho em procedimento."""
        linha = ctx.start.line
        rec = self.receita
        if rec is None:
            self.erro(linha, "devolva só pode aparecer dentro de uma receita")
            if ctx.expr() is not None:
                self.expr(ctx.expr())
            return
        rec.tem_devolva = True
        ctx.rec = rec
        if rec.retorno is None:
            if ctx.expr() is not None:
                self.erro(linha, f"'{rec.nome}' é procedimento (sem dá); use devolva sozinho")
                self.expr(ctx.expr())
        elif ctx.expr() is None:
            self.erro(linha, f"'{rec.nome}' dá {self.desc(rec.retorno)}; escreva devolva com um valor")
        else:
            te = self.expr(ctx.expr())
            self.compativel(rec.retorno, te, ctx.expr(), linha,
                            (f"o tipo devolvido por '{rec.nome}'", "o valor do devolva"))

    # ------------------------------------------------------------ chamadas

    def chamada(self, ctx, em_expr):
        """Regras S1, S25 e S29: a receita existe, foi declarada antes e recebe os argumentos certos."""
        nome = ctx.ID().getText()
        n = normaliza(nome)
        linha = ctx.start.line
        args = ctx.argumento()
        ctx.nome = nome
        if n in NATIVAS:
            ctx.nativa = n
            return self.nativa(ctx, n, args, em_expr, linha)
        ctx.nativa = None
        rec = self.procura(nome)
        if rec is None:
            for a in args:
                self.argumento_solto(a)
            if n in self.receitas_futuras:
                self.erro(linha, f"'{nome}' é chamada antes de ser declarada")
            elif self.globais_futuras.get(n, 0) > linha:
                self.erro(linha, self.nao_declarado(nome, linha))
            elif n in DICA_CHAMADA:
                self.erro(linha, f"'{nome}' não foi declarada; na Quipo use {DICA_CHAMADA[n]}")
            else:
                self.erro(linha, f"'{nome}' não foi declarada")
            return ERRO
        if not isinstance(rec, Receita):
            for a in args:
                self.argumento_solto(a)
            dica = f"; posição de fileira usa @ ({nome}@1)" if isinstance(rec.tipo, Fileira) else ""
            self.erro(linha, f"'{nome}' não é receita{dica}")
            return ERRO
        ctx.rec = rec
        if em_expr and rec.retorno is None:                                # S29
            self.erro(linha, f"'{nome}' é procedimento (não tem dá) e não pode ser usado em expressão")
        if len(args) != len(rec.params):
            for a in args:
                self.argumento_solto(a)
            self.erro(linha, f"'{nome}' recebe {len(rec.params)} argumento(s), mas foram passados {len(args)}")
            return rec.retorno or ERRO
        for a, p in zip(args, rec.params):
            self.argumento_receita(a, p, nome, linha)
        return rec.retorno if rec.retorno is not None else ERRO

    def argumento_solto(self, arg, aceita_fatia=False):
        """Regras S28 e S31: analisa um argumento sem tipo esperado (ou de nativa). Devolve o tipo."""
        if arg.COM() is not None:
            self.erro(arg.start.line, "com N casas só existe nos argumentos de mostre e exiba")
        e = arg.expr(0)
        pf = posfixa_sozinha(e)
        if pf is not None and aceita_fatia:
            pf.fatia_ok = True
        return self.expr(e)

    def argumento_receita(self, arg, p, nome_rec, linha):
        """Regras S25, S26 e S27: o argumento combina com o parâmetro (muda, fileira, ficha)."""
        e = arg.expr(0)
        pf = posfixa_sozinha(e)
        aceita_fatia = isinstance(p.tipo, Fileira) and not p.tipo.tem_faixa
        t = self.argumento_solto(arg, aceita_fatia)
        if t is ERRO or p.tipo is ERRO:
            return
        quem = f"'{p.nome}' de '{nome_rec}'"
        if p.muda:
            # muda: o argumento é uma variável, posição, campo ou fatia, de tipo idêntico
            if pf is None or not pf.eh_lugar:
                self.erro(linha, f"o argumento de {quem} (muda) precisa ser variável, posição, campo ou fatia")
                return
            if not self.pode_alterar(pf.sim, linha, "não pode ser passado a um parâmetro muda"):
                return
        if isinstance(p.tipo, Fileira):
            if not isinstance(t, Fileira):
                self.erro(linha, f"{quem} espera {self.desc(p.tipo)}, veio {self.desc(t)}")
            elif not mesmo_tipo(p.tipo.elem, t.elem):
                self.erro(linha, f"{quem} espera fileira de {p.tipo.elem!r}, veio fileira de {t.elem!r} "
                                 "(o tipo do elemento precisa ser idêntico)")
            elif p.tipo.tem_faixa and (getattr(pf, "eh_fatia", False) or (t.lo, t.hi) != (p.tipo.lo, p.tipo.hi)):
                self.erro(linha, f"{quem} só aceita fileira {p.tipo.lo} até {p.tipo.hi}; "
                                 "para aceitar qualquer faixa declare-o como fileira de " + repr(p.tipo.elem))
            return
        if isinstance(p.tipo, Ficha):
            if t is not p.tipo:
                self.erro(linha, f"{quem} espera a ficha '{p.tipo.nome}', veio {self.desc(t)}")
            return
        if p.muda:
            if t is not p.tipo:
                self.erro(linha, f"{quem} é muda e espera exatamente {self.desc(p.tipo)}, veio {self.desc(t)}")
            return
        self.compativel(p.tipo, t, e, linha, (f"o parâmetro {quem}", "o argumento"))

    def nativa(self, ctx, n, args, em_expr, linha):
        """Regras S12 e S31: número e tipos dos argumentos das funções nativas (item III)."""
        if n in ("mostre", "exiba"):
            if em_expr:
                self.erro(linha, f"'{n}' não devolve valor e não pode ser usada em expressão")
            ctx.casas = []
            for a in args:
                t = self.expr(a.expr(0))
                casas = None
                if a.COM() is not None:
                    casas = self.estatico(a.expr(1), "o número de casas")   # S15
                    if casas is not None and not 0 <= casas <= 10:
                        self.erro(a.start.line, "o número de casas vai de 0 a 10")
                    if t is not ERRO and not eh_numerico(t):
                        self.erro(a.start.line, "com N casas só se aplica a valor numérico")
                ctx.casas.append(casas)
                if t is not ERRO and not eh_escalar(t):                   # S12
                    self.erro(a.start.line, f"'{n}' mostra valores básicos; fileiras e fichas não são mostradas inteiras")
            return ERRO

        def quantos(k):
            if len(args) != k:
                for a in args:
                    self.argumento_solto(a, aceita_fatia=True)
                self.erro(linha, f"'{n}' recebe {k} argumento(s), mas foram passados {len(args)}")
                return False
            return True

        if n in ("pegue_inteiro", "pegue_real", "pegue_texto", "acabou"):
            if not quantos(0):
                return ERRO
            return {"pegue_inteiro": INTEIRO, "pegue_real": REAL, "pegue_texto": TEXTO, "acabou": LOGICO}[n]
        if not quantos(1):
            return ERRO
        t = self.argumento_solto(args[0], aceita_fatia=n in REDUCOES or n in ("tamanho", "primeiro_indice", "ultimo_indice"))
        if t is ERRO:
            return ERRO
        if n in REDUCOES:
            if not isinstance(t, Fileira) or not eh_numerico(t.elem):
                self.erro(linha, f"'{n}' recebe uma fileira numérica (de inteiro, real ou tipo com faixa)")
                return ERRO
            return REAL if n == "media_de" else base(t.elem)
        if n == "tamanho":
            if not isinstance(t, Fileira) and base(t) is not TEXTO:
                self.erro(linha, "'tamanho' recebe uma fileira ou um texto")
                return ERRO
            return INTEIRO
        if n in ("primeiro_indice", "ultimo_indice"):
            if not isinstance(t, Fileira):
                self.erro(linha, f"'{n}' recebe uma fileira")
                return ERRO
            return INTEIRO
        if not eh_escalar(t) or not eh_numerico(t):
            self.erro(linha, f"'{n}' recebe um número")
            return ERRO
        if n == "raiz":
            return REAL
        if n == "absoluto":
            return base(t)
        return INTEIRO                       # inteiro_de, arredonde

    # ------------------------------------------------------------ expressões

    def expr(self, ctx):
        """Analisa qualquer nó de expressão; anota ctx.t e ctx.est e devolve o tipo."""
        metodo = {
            P.ExprContext: self.e_passa,
            P.OuContext: self.e_logica,
            P.EContext: self.e_logica,
            P.NaoContext: self.e_nao,
            P.IgualdadeContext: self.e_igualdade,
            P.RelacionalContext: self.e_relacional,
            P.AditivaContext: self.e_aritmetica,
            P.MultContext: self.e_aritmetica,
            P.UnariaContext: self.e_unaria,
            P.PotenciaContext: self.e_potencia,
            P.PosfixaContext: self.e_posfixa,
            P.PrimariaContext: self.e_primaria,
        }[type(ctx)]
        ctx.est = None
        t = metodo(ctx)
        ctx.t = t
        return t

    def passa(self, ctx, filho):
        t = self.expr(filho)
        ctx.est = filho.est
        return t

    def e_passa(self, ctx):
        return self.passa(ctx, regras(ctx)[0])

    def e_logica(self, ctx):
        """Regra S10: .e. e .ou. só com lógicos."""
        ops = regras(ctx)
        if len(ops) == 1:
            return self.passa(ctx, ops[0])
        nome = ".ou." if isinstance(ctx, P.OuContext) else ".e."
        ok = True
        for o in ops:
            t = self.expr(o)
            if t is ERRO:
                ok = False
            elif base(t) is not LOGICO:
                self.erro(o.start.line, f"{nome} liga valores lógicos, não {self.desc(t)}")
                ok = False
        return LOGICO if ok else ERRO

    def e_nao(self, ctx):
        """Regra S10: .não. só com lógico."""
        if ctx.OP_NAO() is None:
            return self.passa(ctx, regras(ctx)[0])
        t = self.expr(ctx.nao())
        if t is ERRO:
            return ERRO
        if base(t) is not LOGICO:
            self.erro(ctx.start.line, f".não. nega um valor lógico, não {self.desc(t)}")
            return ERRO
        return LOGICO

    def e_igualdade(self, ctx):
        """Regras S9 e S12: = e ~= entre valores do mesmo tipo básico (inteiro com real)."""
        ops = regras(ctx)
        if len(ops) == 1:
            return self.passa(ctx, ops[0])
        a, b = self.expr(ops[0]), self.expr(ops[1])
        if ERRO in (a, b):
            return ERRO
        if not eh_escalar(a) or not eh_escalar(b):
            self.erro(ctx.start.line, "fileiras e fichas não são comparadas inteiras")
            return ERRO
        ba, bb = base(a), base(b)
        if not (ba is bb or (eh_numerico(ba) and eh_numerico(bb))):
            self.erro(ctx.start.line, f"não se compara {self.desc(a)} com {self.desc(b)}")
            return ERRO
        return LOGICO

    def e_relacional(self, ctx):
        """Regra S9: < <= > >= entre números ou entre textos; lógicos não são ordenados."""
        ops = regras(ctx)
        if len(ops) == 1:
            return self.passa(ctx, ops[0])
        a, b = self.expr(ops[0]), self.expr(ops[1])
        if ERRO in (a, b):
            return ERRO
        ba, bb = base(a), base(b)
        if eh_numerico(ba) and eh_numerico(bb) or (ba is TEXTO and bb is TEXTO):
            return LOGICO
        if LOGICO in (ba, bb):
            self.erro(ctx.start.line, "valores lógicos não são ordenados; use = ou ~=")
        else:
            self.erro(ctx.start.line, f"não se ordena {self.desc(a)} com {self.desc(b)}")
        return ERRO

    def e_aritmetica(self, ctx):
        """Regras S7, S8, S14 e S16: + - * / quociente resto, com o cálculo estático."""
        ops = regras(ctx)
        if len(ops) == 1:
            return self.passa(ctx, ops[0])
        sinais = tokens(ctx)
        t = self.expr(ops[0])
        est = ops[0].est
        erro = t is ERRO
        for sinal, o in zip(sinais, ops[1:]):
            u = self.expr(o)
            if erro or u is ERRO:
                erro = True
                continue
            bt, bu = base(t), base(u)
            simbolo = sinal.text
            if not (eh_numerico(bt) and eh_numerico(bu)):
                if sinal.type == P.MAIS and TEXTO in (bt, bu):            # S8
                    self.erro(sinal.line, "não existe concatenação de texto; use mostre[\"total: \", n]")
                else:
                    self.erro(sinal.line, f"'{simbolo}' é para números, não {self.desc(t if not eh_numerico(bt) else u)}")
                erro = True
                continue
            if sinal.type in (P.QUOCIENTE, P.RESTO):                      # S7
                if bt is not INTEIRO or bu is not INTEIRO:
                    self.erro(sinal.line, f"'{simbolo}' é só para inteiros; para reais use /")
                    erro = True
                    continue
                r = INTEIRO
            elif sinal.type == P.BARRA:                                   # S7
                r = REAL
            else:
                r = INTEIRO if (bt is INTEIRO and bu is INTEIRO) else REAL
            if est is not None and o.est is not None:
                try:
                    est = self.calcula(sinal.type, est, o.est, r)
                except ErroEstatico as ex:
                    self.erro(sinal.line, f"{ex} (calculado na compilação)")
                    erro = True
                    continue
            else:
                est = None
            t = r
        if erro:
            return ERRO
        ctx.est = est
        return t

    @staticmethod
    def calcula(op, a, b, r):
        """Regras S14 e S16: uma operação aritmética entre dois valores estáticos."""
        if op == P.MAIS:
            v = a + b
        elif op == P.MENOS:
            v = a - b
        elif op == P.VEZES:
            v = a * b
        elif op == P.BARRA:
            if b == 0:
                raise ErroEstatico("divisão por zero")
            return float(a) / float(b)
        elif op == P.QUOCIENTE:
            return quociente(a, b)
        else:
            return resto(a, b)
        return confere_int(v) if r is INTEIRO else float(v)

    def e_unaria(self, ctx):
        """Regras S14 e S16: '-' unário só com número."""
        if ctx.MENOS() is None:
            return self.passa(ctx, regras(ctx)[0])
        filho = ctx.unaria()
        t = self.expr(filho)
        if t is ERRO:
            return ERRO
        if not eh_numerico(t) or not eh_escalar(t):
            self.erro(ctx.start.line, f"'-' troca o sinal de números, não de {self.desc(t)}")
            return ERRO
        if filho.est is not None:
            v = -filho.est
            if base(t) is INTEIRO and v < INT_MIN:
                self.erro(ctx.start.line, "estouro de inteiro (calculado na compilação)")
                return ERRO
            ctx.est = v
        return base(t)

    def e_potencia(self, ctx):
        """Regras S14 e S16: '^' só com números."""
        ops = regras(ctx)
        if len(ops) == 1:
            return self.passa(ctx, ops[0])
        a, b = self.expr(ops[0]), self.expr(ops[1])
        if ERRO in (a, b):
            return ERRO
        if not (eh_numerico(a) and eh_numerico(b) and eh_escalar(a) and eh_escalar(b)):
            self.erro(ctx.start.line, "'^' é para números")
            return ERRO
        inteiro = base(a) is INTEIRO and base(b) is INTEIRO
        if ops[0].est is not None and ops[1].est is not None:
            try:
                ctx.est = potencia(ops[0].est, ops[1].est, inteiro)
            except ErroEstatico as ex:
                self.erro(ctx.start.line, f"{ex} (calculado na compilação)")
                return ERRO
        return INTEIRO if inteiro else REAL

    # ------------------------------------------------------------ posfixa e seletores

    def e_posfixa(self, ctx):
        prim = ctx.primaria()
        sels = ctx.seletor()
        t = self.expr(prim)
        ctx.eh_lugar = prim.ID() is not None
        ctx.sim = getattr(prim, "sim", None)
        if not sels:
            ctx.est = prim.est
            return t
        if t is ERRO:
            return ERRO
        if prim.ID() is None:
            self.erro(ctx.start.line, "posição e campo só se aplicam a nomes de fileira e ficha")
            return ERRO
        return self.seletores(t, sels, prim.ID().getText(), ctx.start.line, posfixa=ctx)

    def seletores(self, t, sels, nome, linha, alvo=False, posfixa=None):
        """Regras S17, S21 e S28: aplica uma sequência de @ e : a partir do tipo t;
        anota cada seletor. Índice e fatia estáticos fora da fileira são erros."""
        for i, s in enumerate(sels):
            s.nome_base = nome
            if t is ERRO:
                return ERRO
            if isinstance(s, P.CampoFichaContext):
                if not isinstance(t, Ficha):
                    self.erro(linha, f"'{nome}' não é ficha; ':' acessa campo de ficha")
                    return ERRO
                cn = s.ID().getText()
                campo = t.campos.get(normaliza(cn))
                if campo is None:
                    self.erro(linha, f"a ficha '{t.nome}' não tem o campo '{cn}'")
                    return ERRO
                s.posicao = campo[2]
                t = campo[1]
                nome = f"{nome}:{cn}"
                continue
            if not isinstance(t, Fileira):
                self.erro(linha, f"'{nome}' não é fileira; '@' acessa posição de fileira")
                return ERRO
            if isinstance(s, P.FatiaContext):                             # S28
                if alvo:
                    self.erro(linha, "uma fatia não recebe atribuição; ela só aparece como argumento")
                    return ERRO
                if i != len(sels) - 1:
                    self.erro(linha, "nada vem depois de uma fatia")
                    return ERRO
                if posfixa is None or not getattr(posfixa, "fatia_ok", False):
                    self.erro(linha, "uma fatia só aparece como argumento de nativa ou de parâmetro 'fileira de T'")
                    return ERRO
                a, b = s.expr(0), s.expr(1)
                ta, tb = self.expr(a), self.expr(b)
                if ERRO in (ta, tb):
                    return ERRO
                if base(ta) is not INTEIRO or base(tb) is not INTEIRO:
                    self.erro(linha, "os limites da fatia precisam ser inteiros")
                    return ERRO
                if a.est is not None and b.est is not None and t.tem_faixa:
                    x, y = a.est, b.est
                    ok = (x <= y and x >= t.lo and y <= t.hi) or (y == x - 1 and t.lo <= x <= t.hi + 1)
                    if not ok:
                        self.erro(linha, f"fatia {x} até {y} fora da faixa {t.lo} até {t.hi} da fileira '{nome}'")
                        return ERRO
                posfixa.eh_fatia = True
                t = Fileira(t.elem)
                continue
            idx = self.indice(s, linha)
            if idx is ERRO:
                return ERRO
            if s.est is not None and t.tem_faixa and not (t.lo <= s.est <= t.hi):   # S17
                self.erro(linha, f"índice {s.est} fora da faixa {t.lo} até {t.hi} da fileira '{nome}'")
                return ERRO
            nome = f"{nome}@{s.getText()[1:]}"
            t = t.elem
        return t

    def indice(self, s, linha):
        """Tipo e valor estático do índice de um seletor @."""
        s.est = None
        if isinstance(s, (P.IndiceInteiroContext, P.IndiceInteiroNegativoContext)):
            v = int(s.INT_LIT().getText())
            v = -v if isinstance(s, P.IndiceInteiroNegativoContext) else v
            if v < INT_MIN or v > INT_MAX:
                self.erro(linha, "índice fora dos inteiros de 32 bits")
                return ERRO
            s.est = v
            return INTEIRO
        if isinstance(s, (P.IndiceNomeContext, P.IndiceNomeNegativoContext)):
            nome = s.ID().getText()
            sim = self.procura(nome)
            if sim is None or isinstance(sim, Receita):
                self.erro(linha, self.nao_declarado(nome, linha) if sim is None else f"'{nome}' é receita; chame com {nome}[...]")
                return ERRO
            s.sim = sim
            if base(sim.tipo) is not INTEIRO:
                self.erro(linha, "o índice de fileira precisa ser inteiro")
                return ERRO
            if sim.est is not None:
                s.est = -sim.est if isinstance(s, P.IndiceNomeNegativoContext) else sim.est
            return INTEIRO
        e = s.expr()
        t = self.expr(e)
        if t is ERRO:
            return ERRO
        if base(t) is not INTEIRO:
            self.erro(linha, "o índice de fileira precisa ser inteiro" +
                      ("; use inteiro_de[...]" if base(t) is REAL else ""))
            return ERRO
        s.est = e.est
        return INTEIRO

    # ------------------------------------------------------------ primária

    def e_primaria(self, ctx):
        """Regras S1, S18, S19 e S30: literais, nomes, chamadas e devolvido."""
        linha = ctx.start.line
        if ctx.INT_LIT() is not None:
            v = int(ctx.INT_LIT().getText())
            if v > INT_MAX and not (v == INT_MAX + 1 and self.logo_apos_menos(ctx)):   # S18, S19
                self.erro(linha, f"o literal {abreviado(str(v))} não cabe em 32 bits")
                return ERRO
            ctx.est = v
            return INTEIRO
        if ctx.REAL_LIT() is not None:
            texto = ctx.REAL_LIT().getText()
            ctx.est = float(texto)
            if math.isinf(ctx.est):                     # S19: passa do maior real (cerca de 1.8 x 10^308)
                self.erro(linha, f"o literal {abreviado(texto)} não cabe em real")
                return ERRO
            return REAL
        if ctx.TEXTO_LIT() is not None:
            ctx.est = texto_literal(ctx.TEXTO_LIT().getText())
            return TEXTO
        if ctx.VERDADE() is not None:
            ctx.est = True
            return LOGICO
        if ctx.MENTIRA() is not None:
            ctx.est = False
            return LOGICO
        if ctx.DEVOLVIDO() is not None:                                   # S30
            if not self.em_garante:
                self.erro(linha, "devolvido só aparece em garante")
                return ERRO
            return self.receita.retorno
        if ctx.chamada() is not None:
            return self.chamada(ctx.chamada(), em_expr=True)
        if ctx.ID() is not None:
            nome = ctx.ID().getText()
            sim = self.procura(nome)
            if sim is None:
                if normaliza(nome) in NATIVAS or normaliza(nome) in self.receitas_futuras:
                    self.erro(linha, f"'{nome}' é receita; toda chamada usa colchetes: {nome}[...]")
                else:
                    self.erro(linha, self.nao_declarado(nome, linha))
                return ERRO
            if isinstance(sim, Receita):
                self.erro(linha, f"'{nome}' é receita; toda chamada usa colchetes: {nome}[...]")
                return ERRO
            ctx.sim = sim
            ctx.est = sim.est
            return sim.tipo
        return self.passa(ctx, ctx.expr())

    @staticmethod
    def logo_apos_menos(prim):
        pf = prim.parentCtx
        if not isinstance(pf, P.PosfixaContext) or pf.seletor():
            return False
        pot = pf.parentCtx
        if not isinstance(pot, P.PotenciaContext) or len(regras(pot)) != 1:
            return False
        un = pot.parentCtx
        return isinstance(un.parentCtx, P.UnariaContext) and un.parentCtx.MENOS() is not None
