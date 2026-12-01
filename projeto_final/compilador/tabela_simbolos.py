"""Tabela de símbolos encadeada (livro, seção 2.7, Fig. 2.37).

Cada escopo tem a sua tabela e aponta para o escopo que o envolve:

    global  <-  receita  <-  bloco << >>  <-  laço 'conte'  <- ...

A busca de um nome começa no escopo atual e sobe pela cadeia até a global.
"""


class Simbolo:
    """Uma entrada da tabela: o que um nome significa no programa."""

    def __init__(self, nome, categoria, tipo, linha, ordem=0, valor=None):
        self.nome = nome
        self.categoria = categoria     # var, const, param, conte, receita, ficha ou tipo
        self.tipo = tipo
        self.linha = linha             # linha da declaração (para mensagens)
        self.ordem = ordem             # posição do item no arquivo (visibilidade das globais)
        self.valor = valor             # valor de uma constante ('fixo em')
        self.global_ = False
        self.por_referencia = False    # parâmetro fileira/ficha: passado por referência
        self.tem_exige = False         # receita com pré-condição 'exige'
        self.nome_ir = None            # nome no LLVM IR, preenchido pelo gerador


class Escopo:
    """Tabela de um escopo, ligada à do escopo que o envolve."""

    def __init__(self, anterior=None, global_=False):
        self.tabela = {}               # nome -> Simbolo
        self.anterior = anterior
        self.global_ = global_
