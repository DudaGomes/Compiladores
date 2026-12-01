"""Expressões de tipo da Quipo (livro, seção 6.3.1).

    básicos .............. inteiro, real, texto, logico
    fileira A até B de T . array(A..B, T)       vetor com faixa de índices
    ficha Nome ........... record(campos)       equivalência por NOME
    tipo Nome é T de A até B   subtipo com faixa de valores (T = inteiro ou real)
    receita .............. s1 x ... x sn -> t

Dois tipos internos completam o conjunto:
    vazio ... "tipo" do resultado de um procedimento (receita sem 'dá');
    erro .... tipo de uma subexpressão que já falhou: propaga sem gerar
              mensagem nova, evitando a cascata de erros.
"""


class Tipo:
    escalar = False          # pode ser guardado com 'recebe', comparado, mostrado

    def __eq__(self, outro):
        return self is outro

    def __hash__(self):
        return id(self)


class Basico(Tipo):
    escalar = True

    def __init__(self, nome):
        self.nome = nome

    def __str__(self):
        return self.nome


INTEIRO = Basico('inteiro')
REAL = Basico('real')
TEXTO = Basico('texto')
LOGICO = Basico('logico')


class _Especial(Tipo):
    def __init__(self, nome):
        self.nome = nome

    def __str__(self):
        return self.nome


VAZIO = _Especial('vazio')
ERRO = _Especial('erro')


class Faixa(Tipo):
    """tipo Nome é inteiro|real de lo até hi: valores restritos a [lo, hi]."""
    escalar = True

    def __init__(self, nome, base, lo, hi):
        self.nome, self.base, self.lo, self.hi = nome, base, lo, hi

    def __str__(self):
        return self.nome


class Fileira(Tipo):
    """fileira lo até hi de elemento. Equivalência estrutural (faixa e elemento)."""

    def __init__(self, lo, hi, elemento):
        self.lo, self.hi, self.elemento = lo, hi, elemento

    @property
    def tamanho(self):
        return self.hi - self.lo + 1

    def __eq__(self, outro):
        return (isinstance(outro, Fileira) and (self.lo, self.hi) == (outro.lo, outro.hi)
                and mesmo_tipo(self.elemento, outro.elemento))

    def __hash__(self):
        return hash((self.lo, self.hi))

    def __str__(self):
        return f'fileira {self.lo} até {self.hi} de {self.elemento}'


class Ficha(Tipo):
    """Registro; os campos ficam em ordem de declaração."""

    def __init__(self, nome):
        self.nome = nome
        self.campos = {}

    def indice(self, campo):
        return list(self.campos).index(campo)

    def __str__(self):
        return self.nome


class Receita(Tipo):
    def __init__(self, parametros, retorno):
        self.parametros = parametros      # lista de (nome, tipo)
        self.retorno = retorno


# ---------------------------------------------------------------- utilidades
def base(t):
    """Tipo-base: um tipo com faixa se comporta como inteiro ou real."""
    return t.base if isinstance(t, Faixa) else t


def numerico(t):
    return base(t) in (INTEIRO, REAL)


def inteiro(t):
    return base(t) is INTEIRO


def mesmo_tipo(a, b):
    if isinstance(a, Fileira) or isinstance(b, Fileira):
        return a == b
    return a is b


def atribuivel(destino, origem):
    """origem pode ser guardada em destino? (única conversão: inteiro -> real)"""
    if destino is ERRO or origem is ERRO:
        return True
    if not (destino.escalar and origem.escalar):
        return False
    d, o = base(destino), base(origem)
    return d is o or (d is REAL and o is INTEIRO)


def zero_inicial(t):
    """O valor inicial do tipo pode ser obtido zerando os bytes?"""
    if isinstance(t, Faixa):
        return t.lo == 0
    if t is TEXTO:
        return False                    # texto inicial aponta para ""
    if isinstance(t, Fileira):
        return zero_inicial(t.elemento)
    if isinstance(t, Ficha):
        return all(zero_inicial(c) for c in t.campos.values())
    return True
