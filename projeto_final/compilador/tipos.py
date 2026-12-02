"""Quipo — tipos e símbolos usados pela análise semântica e pela geração de código."""
import unicodedata

INT_MIN = -2**31
INT_MAX = 2**31 - 1


def normaliza(txt):
    """Forma de comparação de nomes: NFD, sem marcas combinantes, minúsculas."""
    d = unicodedata.normalize("NFD", txt)
    return "".join(c for c in d if unicodedata.category(c) != "Mn").lower()


def real_curto(x):
    """Real com o menor número de casas que o representa, com pelo menos uma."""
    s = repr(float(x))
    return s if ("." in s or "e" in s or "n" in s) else s + ".0"


def valor_texto(v):
    if isinstance(v, bool):
        return "verdade" if v else "mentira"
    if isinstance(v, float):
        return real_curto(v)
    return str(v)


class Tipo:
    pass


class Basico(Tipo):
    def __init__(self, nome):
        self.nome = nome

    def __repr__(self):
        return self.nome


INTEIRO = Basico("inteiro")
REAL = Basico("real")
TEXTO = Basico("texto")
LOGICO = Basico("lógico")


class Erro(Tipo):
    """Tipo de uma expressão que já gerou erro; evita erros em cascata."""
    def __repr__(self):
        return "?"


ERRO = Erro()


class Faixa(Tipo):
    def __init__(self, nome, base, lo, hi):
        self.nome, self.base, self.lo, self.hi = nome, base, lo, hi

    def __repr__(self):
        return self.nome


class Fileira(Tipo):
    """Fileira com faixa (lo e hi estáticos) ou sem faixa (parâmetro ou fatia)."""
    def __init__(self, elem, lo=None, hi=None):
        self.elem, self.lo, self.hi = elem, lo, hi

    @property
    def tem_faixa(self):
        return self.lo is not None

    def __repr__(self):
        if self.tem_faixa:
            return f"fileira {self.lo} até {self.hi} de {self.elem!r}"
        return f"fileira de {self.elem!r}"


class Ficha(Tipo):
    def __init__(self, nome):
        self.nome = nome
        self.campos = {}      # nome normalizado -> (nome original, tipo, posição)

    def __repr__(self):
        return self.nome


def base(t):
    return t.base if isinstance(t, Faixa) else t


def celulas(t):
    """Quantos valores simples um tipo guarda (uma fileira de 10 fichas de 3 campos: 30)."""
    if isinstance(t, Fileira) and t.tem_faixa:
        return (t.hi - t.lo + 1) * celulas(t.elem)
    if isinstance(t, Ficha):
        return sum(celulas(c[1]) for c in t.campos.values())
    return 1


def eh_numerico(t):
    return base(t) in (INTEIRO, REAL)


def eh_escalar(t):
    """Tipo básico ou com faixa: o que pode ser guardado com vale, mostrado e comparado."""
    return isinstance(base(t), Basico)


def mesmo_tipo(a, b):
    """Identidade de tipos, usada para muda e para elementos de fileira."""
    if a is b:
        return True
    if isinstance(a, Fileira) and isinstance(b, Fileira):
        return mesmo_tipo(a.elem, b.elem) and (a.lo, a.hi) == (b.lo, b.hi)
    return False


class Simbolo:
    """Variável, constante, parâmetro ou variável de conte."""
    def __init__(self, nome, tipo, tipo_sim, linha, glob=False, muda=False, est=None):
        self.nome = nome          # como foi escrito
        self.tipo = tipo
        self.tipo_sim = tipo_sim  # 'var', 'const', 'param', 'conte'
        self.linha = linha
        self.glob = glob
        self.muda = muda
        self.est = est            # valor estático de uma constante
        self.ir = None            # preenchido pela geração de código

    @property
    def gravavel(self):
        return self.tipo_sim == "var" or (self.tipo_sim == "param" and self.muda)


class Receita:
    def __init__(self, nome, linha):
        self.nome = nome
        self.linha = linha
        self.params = []          # lista de Simbolo
        self.retorno = None       # Tipo ou None (procedimento)
        self.tem_devolva = False
        self.tipo_sim = "receita"
        self.ir = None
