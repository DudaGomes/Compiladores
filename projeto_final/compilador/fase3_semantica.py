"""FASE 3: análise semântica (regras S1 a S27 de docs/regras.md).

Percorre a árvore sintática em duas passadas (livro, seções 2.7, 6.3 e 6.5):

  1ª passada, em ordem: tipos com faixa, fichas, constantes globais e as
     assinaturas de todas as receitas (por isso uma receita pode ser chamada
     antes da linha em que é declarada);
  2ª passada, em ordem: variáveis globais, sentenças do programa principal e
     corpos das receitas.

Além de verificar, a análise ANOTA a árvore para o gerador de código:
cada expressão recebe .tipo e .const (o valor, se for expressão constante),
cada nome recebe .simbolo e cada seletor (@, :) recebe o tipo sobre o qual age.
Toda subexpressão com erro recebe o tipo ERRO, que não gera novas mensagens.
"""
from gerado.QuipoParser import QuipoParser as P

import tipos as T
from fase1_lexica import decodificar_texto
from tabela_simbolos import Escopo, Simbolo
from tipos import ERRO, INTEIRO, LOGICO, REAL, TEXTO, VAZIO

MAIOR_FILEIRA = 100_000_000

NATIVAS = {
    'mostre', 'exiba', 'pegue_inteiro', 'pegue_real', 'pegue_texto', 'acabou',
    'soma_de', 'produto_de', 'maior_de', 'menor_de', 'media_de',
    'tamanho', 'primeiro_indice', 'ultimo_indice', 'comprimento',
    'raiz', 'absoluto', 'inteiro_de',
}
REDUCOES = ('soma_de', 'produto_de', 'maior_de', 'menor_de', 'media_de')
ARTIGO = {'receita': 'uma receita', 'ficha': 'uma ficha', 'tipo': 'um tipo'}

# Nomes de outras linguagens: dica dada só quando o nome NÃO foi declarado
# (assim 'media' ou 'soma' continuam livres para serem nomes de variável).
DICA_VALOR = {'true': 'verdade', 'false': 'mentira', 'verdadeiro': 'verdade',
              'falso': 'mentira'}
DICA_TIPO = {'int': 'inteiro', 'float': 'real', 'double': 'real', 'string': 'texto',
             'str': 'texto', 'bool': 'logico', 'boolean': 'logico'}
DICA_CHAMADA = {'print': 'mostre', 'escreva': 'mostre', 'printf': 'mostre',
                'leia': 'pegue_inteiro', 'input': 'pegue_texto', 'media': 'media_de',
                'soma': 'soma_de', 'maior': 'maior_de', 'menor': 'menor_de',
                'produto': 'produto_de', 'sum': 'soma_de', 'max': 'maior_de',
                'min': 'menor_de'}


class AnalisadorSemantico:
    def __init__(self):
        self.erros = []                        # (linha, mensagem)
        self.global_ = Escopo(global_=True)
        self.escopo = self.global_
        self.ordem_atual = 0                   # item do arquivo sendo analisado
        self.receita_atual = None
        self.devolvas = 0                      # 'devolva' encontrados na receita atual
        self.lacos = 0                         # profundidade de laços (para 'basta')
        self.globais_futuras = {}              # nome -> linha (mensagens mais claras)
        self.itens_arquivo = {}                # nome -> (linha, categoria) dos itens do arquivo

    # =================================================================== programa
    def analisar(self, arvore):
        """Executa as duas passadas e devolve a lista (linha, mensagem) ordenada."""
        itens = arvore.item()
        for item in itens:
            d = item.sentenca() and item.sentenca().declaracao()
            if d:
                self.globais_futuras.setdefault(d.ID().getText(), d.start.line)
            self.registrar_item(item, d)
        for i, item in enumerate(itens, 1):                  # 1ª passada
            self.ordem_atual = i
            if item.declTipo():
                self.decl_tipo(item.declTipo(), i)
            elif item.declFicha():
                self.decl_ficha(item.declFicha(), i)
            elif item.declReceita():
                self.assinatura(item.declReceita(), i)
            elif self._eh_constante(item):
                self.declaracao(item.sentenca().declaracao(), ordem=i)
        for i, item in enumerate(itens, 1):                  # 2ª passada
            self.ordem_atual = i
            if item.declReceita():
                self.corpo_receita(item.declReceita())
            elif item.sentenca() and not self._eh_constante(item):
                self.sentenca(item.sentenca(), ordem=i)
        self.erros.sort(key=lambda e: e[0])
        return self.erros

    def registrar_item(self, item, d):
        """Guarda nome, linha e categoria de cada item do arquivo. Serve só para
        mensagens: dizer 'só é declarado na linha N' quando o uso vem antes."""
        for decl, cat in ((item.declTipo(), 'tipo'), (item.declFicha(), 'ficha'),
                          (item.declReceita(), 'receita')):
            if decl:
                self.itens_arquivo.setdefault(decl.ID().getText(), (decl.start.line, cat))
        if d:
            cat = 'const' if d.FIXO() else 'var'
            self.itens_arquivo.setdefault(d.ID().getText(), (d.start.line, cat))

    def declarado_depois(self, tok, categorias):
        """Linha em que 'tok' é declarado mais abaixo no arquivo (ou None)."""
        linha, cat = self.itens_arquivo.get(tok.text, (0, None))
        return linha if cat in categorias and linha > tok.line else None

    @staticmethod
    def _eh_constante(item):
        d = item.sentenca() and item.sentenca().declaracao()
        return bool(d) and d.FIXO() is not None

    def erro(self, tok_ou_linha, msg):
        linha = tok_ou_linha if isinstance(tok_ou_linha, int) else tok_ou_linha.line
        self.erros.append((linha, msg))

    # ======================================================= nomes e escopos
    def buscar(self, nome):
        """Regra S1: procura o nome do escopo atual até o global. Uma global só é
        visível a partir da sua linha (campo 'ordem')."""
        e = self.escopo
        while e is not None:
            s = e.tabela.get(nome)
            if s is not None:
                if e.global_ and s.categoria in ('var', 'const', 'ficha', 'tipo') \
                        and s.ordem >= self.ordem_atual:
                    return None
                return s
            e = e.anterior
        return None

    def declarar(self, simb, tok):
        """Regras S2, S3 e S4: registra o nome no escopo atual, se for permitido."""
        nome = simb.nome
        if nome in NATIVAS:                                              # S2
            self.erro(tok, f"'{nome}' é uma função nativa e não pode ser redeclarada")
            if simb.categoria != 'receita':      # registra assim mesmo: evita cascata
                simb.tipo = ERRO
            self.escopo.tabela.setdefault(nome, simb)
            return False
        if self.escopo.global_:                                          # S3
            if nome in self.global_.tabela:
                outro = self.global_.tabela[nome]
                if outro.linha > tok.line:       # o outro foi registrado na 1ª passada
                    self.erro(outro.linha, f"'{nome}' já foi declarado na linha {tok.line}")
                else:
                    self.erro(tok, f"'{nome}' já foi declarado na linha {outro.linha}")
                return False
            simb.global_ = True
        else:                                                            # S4
            e = self.escopo
            while e is not None and not e.global_:
                if nome in e.tabela:
                    self.erro(tok, f"'{nome}' já foi declarado neste trecho "
                                   f"(linha {e.tabela[nome].linha})")
                    return False
                e = e.anterior
            g = self.global_.tabela.get(nome)
            if g is not None and g.categoria in ARTIGO:
                self.erro(tok, f"'{nome}' já é o nome de {ARTIGO[g.categoria]}")
                return False
        self.escopo.tabela[nome] = simb
        return True

    def entrar(self):
        self.escopo = Escopo(self.escopo)

    def sair(self):
        self.escopo = self.escopo.anterior

    def nao_declarado(self, nome):
        linha = self.globais_futuras.get(nome)
        if linha is not None:
            if self.receita_atual is not None:
                return (f"'{nome}' só é declarada na linha {linha}; uma receita só enxerga as "
                        f"globais declaradas antes dela")
            return f"'{nome}' é usado antes de ser declarado (linha {linha})"
        dica = DICA_VALOR.get(nome.lower())
        return f"'{nome}' não foi declarado" + (f": na Quipo use '{dica}'" if dica else "")

    def usar_nome(self, tok):
        """Uso de um nome como valor numa expressão (precisa ser variável ou constante)."""
        s = self.buscar(tok.text)
        if s is None:
            if tok.text in NATIVAS:
                self.erro(tok, f"'{tok.text}' é uma função nativa: chame-a com {tok.text}[...]")
            else:
                self.erro(tok, self.nao_declarado(tok.text))
            return None
        if s.categoria == 'receita':
            self.erro(tok, f"'{tok.text}' é uma receita: chame-a com {tok.text}[...]")
            return None
        if s.categoria in ('ficha', 'tipo'):
            self.erro(tok, f"'{tok.text}' é um tipo, não um valor")
            return None
        return s

    # ============================================================ ITEM I: tipos
    def tipo_basico(self, ctx):
        if ctx.T_INTEIRO(): return INTEIRO
        if ctx.T_REAL(): return REAL
        if ctx.T_TEXTO(): return TEXTO
        return LOGICO

    def tipo_nomeado(self, tok, permitidos):
        """Nome de uma ficha ou de um tipo com faixa usado como tipo."""
        s = self.buscar(tok.text)
        if s is None or s.categoria not in ('ficha', 'tipo'):
            linha = self.declarado_depois(tok, ('ficha', 'tipo')) if s is None else None
            dica = DICA_TIPO.get(tok.text.lower())
            if linha is not None:
                self.erro(tok, f"o tipo '{tok.text}' só é declarado na linha {linha} "
                               f"(fichas e tipos com faixa precisam vir antes do uso)")
            elif dica:
                self.erro(tok, f"tipo '{tok.text}' não declarado: na Quipo use '{dica}'")
            else:
                self.erro(tok, f"tipo '{tok.text}' não declarado")
            return ERRO
        if s.categoria not in permitidos:
            return None
        return s.tipo

    def tipo(self, ctx):
        """tipo básico | fileira A até B de T | nome de ficha ou de tipo com faixa."""
        if ctx.tipoBasico():
            return self.tipo_basico(ctx.tipoBasico())
        if ctx.FILEIRA():
            return self.tipo_fileira(ctx)
        return self.tipo_nomeado(ctx.ID().getSymbol(), ('ficha', 'tipo'))

    def tipo_fileira(self, ctx):
        """Regra S7: fileira A até B de T, com A e B inteiros constantes e A <= B."""
        lo, hi = (self.limite_de_fileira(l) for l in ctx.limite())
        el = ctx.tipoElem()
        if el.tipoBasico():
            elem = self.tipo_basico(el.tipoBasico())
        else:
            elem = self.tipo_nomeado(el.ID().getSymbol(), ('ficha', 'tipo'))
        if lo is None or hi is None or elem is ERRO:
            return ERRO
        if lo > hi:
            self.erro(ctx.start, f"faixa de fileira vazia: {lo} até {hi} "
                                 f"(o início precisa ser menor ou igual ao fim)")
            return ERRO
        if hi - lo + 1 > MAIOR_FILEIRA:
            self.erro(ctx.start, f"fileira grande demais ({hi - lo + 1} posições; o máximo "
                                 f"é {MAIOR_FILEIRA})")
            return ERRO
        return T.Fileira(lo, hi, elem)

    def limite_de_fileira(self, ctx):
        if ctx.ID():
            tok = ctx.ID().getSymbol()
            s = self.buscar(tok.text)
            if s is None or s.categoria != 'const':
                self.erro(tok, self.limite_nao_constante(tok, s, "declarada com 'fixo em'"))
                return None
            if s.tipo is ERRO:                   # o erro da constante já foi informado
                return None
            if s.tipo is not INTEIRO:
                self.erro(tok, f"o limite '{tok.text}' precisa ser uma constante inteira")
                return None
            return s.valor
        return (-1 if ctx.MENOS() else 1) * int(ctx.INT_LIT().getText())

    def limite_nao_constante(self, tok, s, exigencia):
        """Mensagem para um limite que não é constante (ou cuja constante vem depois)."""
        linha = self.declarado_depois(tok, ('const',)) if s is None else None
        if linha is not None:
            return (f"a constante '{tok.text}' só é declarada na linha {linha}; o limite "
                    f"precisa ser uma constante 'fixo em' declarada antes")
        return f"o limite '{tok.text}' precisa ser uma constante {exigencia}"

    def decl_tipo(self, ctx, ordem):
        """Regra S9: tipo Nome é inteiro|real de A até B."""
        tok = ctx.ID().getSymbol()
        base = INTEIRO if ctx.tipoNumerico().T_INTEIRO() else REAL
        lo, hi = (self.limite_de_tipo(l, base) for l in ctx.limiteNum())
        if lo is not None and hi is not None and lo > hi:
            self.erro(ctx.start, f"faixa vazia no tipo '{tok.text}': {lo} até {hi}")
            lo = None
        tipo = T.Faixa(tok.text, base, lo, hi) if None not in (lo, hi) else ERRO
        self.declarar(Simbolo(tok.text, 'tipo', tipo, tok.line, ordem), tok)

    def limite_de_tipo(self, ctx, base):
        """Limite literal ou constante; num tipo real, limite inteiro vira real."""
        if ctx.ID():
            s = self.buscar(ctx.ID().getText())
            if s is not None and s.categoria == 'const' and s.tipo is ERRO:
                return None                      # o erro da constante já foi informado
            if s is None or s.categoria != 'const' or not T.numerico(s.tipo):
                self.erro(ctx.start, self.limite_nao_constante(
                    ctx.ID().getSymbol(), s, "numérica declarada com 'fixo em'"))
                return None
            if base is INTEIRO and s.tipo is REAL:
                self.erro(ctx.start, "um tipo inteiro não aceita limite real")
                return None
            return float(s.valor) + 0.0 if base is REAL else s.valor
        sinal = -1 if ctx.MENOS() else 1
        if ctx.REAL_LIT():
            if base is INTEIRO:
                self.erro(ctx.start, "um tipo inteiro não aceita limite real")
                return None
            return sinal * float(ctx.REAL_LIT().getText()) + 0.0      # + 0.0 tira o -0.0
        v = sinal * int(ctx.INT_LIT().getText())
        return float(v) + 0.0 if base is REAL else v

    def decl_ficha(self, ctx, ordem):
        """Regra S8: campos distintos, de tipo básico, com faixa ou fileira deles."""
        tok = ctx.ID().getSymbol()
        ficha = T.Ficha(tok.text)
        for c in ctx.campo():
            ct = c.ID().getSymbol()
            if self.contem_a_si_mesma(c.tipo(), tok.text):
                self.erro(ct, f"uma ficha não pode conter a si mesma (campo '{ct.text}' "
                              f"é do tipo '{tok.text}')")
                t = ERRO
            else:
                t = self.tipo(c.tipo()) or ERRO
            if isinstance(t, T.Ficha):
                self.erro(ct, "uma ficha não pode ter campo do tipo ficha")
                t = ERRO
            elif isinstance(t, T.Fileira) and isinstance(t.elemento, T.Ficha):
                self.erro(ct, "um campo de ficha não pode ser fileira de fichas")
                t = ERRO
            if ct.text in NATIVAS:
                self.erro(ct, f"'{ct.text}' é uma função nativa e não pode ser nome de campo")
                continue
            if ct.text in ficha.campos:
                self.erro(ct, f"campo '{ct.text}' repetido na ficha '{tok.text}'")
                continue
            ficha.campos[ct.text] = t
        self.declarar(Simbolo(tok.text, 'ficha', ficha, tok.line, ordem), tok)
        ctx.ficha = ficha

    @staticmethod
    def contem_a_si_mesma(tipo_ctx, nome_ficha):
        """Regra S8: o campo é da própria ficha (ou fileira dela)?"""
        nomeado = tipo_ctx.ID() or (tipo_ctx.FILEIRA() and tipo_ctx.tipoElem().ID())
        return bool(nomeado) and nomeado.getText() == nome_ficha

    # ===================================================== declaração (I e V)
    def declaracao(self, ctx, ordem=None):
        """Regras S5 e S6: 'nome é T', 'nome é T vale expr' ou 'nome é T fixo em literal'."""
        tok = ctx.ID().getSymbol()
        t = self.tipo(ctx.tipo()) or ERRO
        if ctx.FIXO():                                                   # S5
            lt, valor = self.literal(ctx.literal())
            if t is not ERRO and not isinstance(t, T.Basico):
                self.erro(tok, "uma constante precisa ser de tipo básico")
                t = ERRO
            elif t is not ERRO and not T.atribuivel(t, lt):
                self.erro(ctx.literal().start, f"a constante '{tok.text}' é {t}, mas o valor é {lt}")
                t, valor = ERRO, None        # tipo de erro: sem cascata e sem contas com o valor
            if t is REAL and isinstance(valor, int):
                valor = float(valor)
            simb = Simbolo(tok.text, 'const', t, tok.line, ordem or 0, valor)
        else:
            if ctx.VALE():                                               # S6
                te = self.expr(ctx.expr())
                if t is not ERRO and not t.escalar:
                    self.erro(ctx.VALE().getSymbol(), "'vale' só pode ser usado com tipo básico "
                              "ou tipo com faixa")
                else:
                    self.armazenar(t, ctx.expr(), te, f"'{tok.text}'")
            simb = Simbolo(tok.text, 'var', t, tok.line, ordem or 0)
        if self.declarar(simb, tok):
            ctx.simbolo = simb

    def literal(self, ctx):
        if ctx.TEXTO_LIT():
            return TEXTO, decodificar_texto(ctx.TEXTO_LIT().getText())
        if ctx.VERDADE():
            return LOGICO, True
        if ctx.MENTIRA():
            return LOGICO, False
        sinal = -1 if ctx.MENOS() else 1
        if ctx.INT_LIT():
            return INTEIRO, sinal * int(ctx.INT_LIT().getText())
        return REAL, sinal * float(ctx.REAL_LIT().getText())

    def armazenar(self, destino, expr_ctx, te, descricao):
        """Regras S10, S11 e S12: um valor do tipo 'te' pode ser guardado em 'destino'?
        Se o destino tem faixa e o valor é constante, a faixa é verificada aqui."""
        if destino is ERRO or te is ERRO:
            return
        if not T.atribuivel(destino, te):
            self.erro(expr_ctx.start, f"{descricao} é {destino}, mas o valor é {te}")
            return
        if isinstance(destino, T.Faixa):
            c = getattr(expr_ctx, 'const', None)
            if c is not None and not (destino.lo <= c <= destino.hi):
                self.erro(expr_ctx.start, f"o valor {c} está fora da faixa {destino.lo} até "
                                          f"{destino.hi} do tipo '{destino.nome}'")

    # ========================================================= ITEM V: receitas
    def assinatura(self, ctx, ordem):
        """Regra S22 (1ª passada): registra parâmetros e tipo de retorno da receita."""
        tok = ctx.ID().getSymbol()
        params, vistos = [], set()
        for p in ctx.param():
            pt = p.ID().getSymbol()
            t = self.tipo(p.tipo()) or ERRO
            if pt.text in vistos:
                self.erro(pt, f"parâmetro '{pt.text}' repetido")
            vistos.add(pt.text)
            params.append((pt.text, t, pt))
        retorno = VAZIO
        if ctx.tipoRetorno():
            tr = ctx.tipoRetorno()
            if tr.tipoBasico():
                retorno = self.tipo_basico(tr.tipoBasico())
            else:
                retorno = self.tipo_nomeado(tr.ID().getSymbol(), ('tipo',))
                if retorno is None:
                    self.erro(tr.start, "uma receita só devolve tipo básico ou tipo com faixa")
                    retorno = ERRO
        simb = Simbolo(tok.text, 'receita', T.Receita([(n, t) for n, t, _ in params], retorno),
                       tok.line, ordem)
        simb.tem_exige = ctx.EXIGE() is not None
        ctx.simbolo = simb
        ctx.params_brutos = params
        self.declarar(simb, tok)

    def corpo_receita(self, ctx):
        """Regras S23 e S24 (2ª passada): parâmetros, exigência e corpo da receita."""
        simb = ctx.simbolo
        anterior = self.escopo
        self.escopo = Escopo(self.global_)
        self.receita_atual, self.devolvas, self.lacos = simb, 0, 0
        ctx.params_simbolos = []
        for nome, t, tok in ctx.params_brutos:
            ps = Simbolo(nome, 'param', t, tok.line)
            ps.por_referencia = isinstance(t, (T.Fileira, T.Ficha))
            if nome in self.escopo.tabela:
                continue
            if self.declarar(ps, tok):
                ctx.params_simbolos.append(ps)
            else:                                # registra assim mesmo: evita cascata
                ps.tipo = ERRO
                self.escopo.tabela[nome] = ps
        if ctx.EXIGE():                                                  # S23
            t = self.expr(ctx.expr())
            if t not in (LOGICO, ERRO):
                self.erro(ctx.expr().start, f"a exigência de '{simb.nome}' precisa ser lógica, "
                                            f"mas é {t}")
        self.bloco(ctx.bloco(), novo_escopo=False)
        if simb.tipo.retorno is not VAZIO and self.devolvas == 0:        # S24
            self.erro(ctx.ID().getSymbol(), f"a receita '{simb.nome}' dá "
                      f"{simb.tipo.retorno} mas não tem nenhum 'devolva'")
        self.escopo = anterior
        self.receita_atual = None
        self.lacos = 0

    # ======================================================= ITEM IV: sentenças
    def bloco(self, ctx, novo_escopo=True):
        if novo_escopo:
            self.entrar()
        for s in ctx.sentenca():
            self.sentenca(s)
        if novo_escopo:
            self.sair()

    def sentenca(self, ctx, ordem=None):
        """Despacha para s_<Regra> conforme o tipo da sentença."""
        filho = ctx.getChild(0)
        nome = type(filho).__name__[:-len('Context')]
        if nome == 'Declaracao':
            self.declaracao(filho, ordem)
        else:
            getattr(self, 's_' + nome)(filho)

    def s_Atribuicao(self, ctx):
        """Regra S11: alvo recebe expr."""
        te = self.expr(ctx.expr())
        alvo = ctx.alvo()
        tok = alvo.ID().getSymbol()
        s = self.buscar(tok.text)
        alvo.simbolo = s
        if s is None:
            if tok.text in NATIVAS:
                self.erro(tok, f"'{tok.text}' é uma função nativa e não pode receber valor")
            else:
                self.erro(tok, self.nao_declarado(tok.text))
            return
        if s.categoria == 'const':                                       # S5
            self.erro(tok, f"'{tok.text}' é uma constante e não pode receber valor")
            return
        if s.categoria == 'conte':
            self.erro(tok, f"'{tok.text}' é a variável do 'conte' e não pode receber valor")
            return
        if s.categoria not in ('var', 'param'):
            self.erro(tok, f"'{tok.text}' é {ARTIGO[s.categoria]} e não pode receber valor")
            return
        t = self.seletores(s.tipo, alvo.seletor(), tok.text)
        if t is ERRO:
            return
        if not t.escalar:
            self.erro(tok, f"não é possível atribuir de uma vez a '{alvo.getText()}', que é {t}; "
                           f"atribua elemento a elemento ou campo a campo")
            return
        alvo.tipo = t
        self.armazenar(t, ctx.expr(), te, f"'{alvo.getText()}'")

    def s_Chamada(self, ctx):
        self.chamada(ctx, em_expressao=False)

    def s_Condicional(self, ctx):
        """Regra S19: quando C << ... >> contrario ..."""
        self.condicao(ctx.expr(), "'quando'")
        for b in ctx.bloco():                    # bloco do 'quando' e do 'contrario'
            self.bloco(b)
        if ctx.condicional():
            self.s_Condicional(ctx.condicional())

    def condicao(self, ctx, onde):
        t = self.expr(ctx)
        if t not in (LOGICO, ERRO):
            self.erro(ctx.start, f"a condição de {onde} precisa ser lógica, mas é {t}")

    def s_Durante(self, ctx):
        """Regra S19: durante C << ... >>"""
        self.condicao(ctx.expr(), "'durante'")
        self.lacos += 1
        self.bloco(ctx.bloco())
        self.lacos -= 1

    def s_Conte(self, ctx):
        """Regra S20: conte i em A até B pulando P << ... >>"""
        for e in ctx.expr():
            t = self.expr(e)
            if t is not ERRO and not T.inteiro(t):
                self.erro(e.start, f"os limites do 'conte' precisam ser inteiros, mas um é {t} "
                                   f"(use inteiro_de)")
        if ctx.PULANDO() and int(ctx.INT_LIT().getText()) == 0:
            self.erro(ctx.INT_LIT().getSymbol(), "o passo do 'conte' não pode ser zero")
        tok = ctx.ID().getSymbol()
        self.entrar()
        simb = Simbolo(tok.text, 'conte', INTEIRO, tok.line)
        if not self.declarar(simb, tok):
            self.escopo.tabela[tok.text] = simb      # registra assim mesmo: evita cascata
        ctx.simbolo = simb
        self.lacos += 1
        self.bloco(ctx.bloco())
        self.lacos -= 1
        self.sair()

    def s_Interrupcao(self, ctx):
        """Regra S21: 'basta' só dentro de laço."""
        if self.lacos == 0:
            self.erro(ctx.start, "'basta' só pode ser usado dentro de 'durante' ou 'conte'")

    def s_Retorno(self, ctx):
        """Regra S24: devolva [expr]."""
        r = self.receita_atual
        ctx.receita = r
        te = self.expr(ctx.expr()) if ctx.expr() else None
        if r is None:
            self.erro(ctx.start, "'devolva' só pode ser usado dentro de uma receita")
            return
        self.devolvas += 1
        retorno = r.tipo.retorno
        if retorno is VAZIO:
            if ctx.expr():
                self.erro(ctx.start, f"a receita '{r.nome}' não tem 'dá', então 'devolva' "
                                     f"não pode ter valor")
        elif not ctx.expr():
            self.erro(ctx.start, f"a receita '{r.nome}' dá {retorno}: 'devolva' precisa de um valor")
        else:
            self.armazenar(retorno, ctx.expr(), te, f"o valor devolvido por '{r.nome}'")

    # ================================================ acesso a fileira e ficha
    def seletores(self, t, sels, nome):
        """Regras S13 e S14: aplica v@i e r:campo em sequência; devolve o tipo final."""
        caminho = nome
        for sel in sels:
            sel.tipo_base = t
            if sel.ARROBA():
                ti, c = self.indice(sel.indice())
                if t is not ERRO and not isinstance(t, T.Fileira):
                    self.erro(sel.start, f"'{caminho}' não é uma fileira (é {t})")
                    t = ERRO
                if ti is not ERRO and not T.inteiro(ti):
                    self.erro(sel.indice().start, f"o índice de fileira precisa ser inteiro, "
                                                  f"mas é {ti}")
                    t = ERRO
                if t is not ERRO:
                    if c is not None and not (t.lo <= c <= t.hi):
                        self.erro(sel.indice().start, f"índice {c} fora da faixa {t.lo} até "
                                                      f"{t.hi} da fileira '{caminho}'")
                    t = t.elemento
            else:
                campo = sel.ID().getSymbol()
                if t is not ERRO and not isinstance(t, T.Ficha):
                    self.erro(sel.start, f"'{caminho}' não é uma ficha (é {t})")
                    t = ERRO
                elif t is not ERRO and campo.text not in t.campos:
                    self.erro(campo, f"a ficha '{t}' não tem o campo '{campo.text}'")
                    t = ERRO
                elif t is not ERRO:
                    sel.indice_campo = t.indice(campo.text)
                    t = t.campos[campo.text]
            caminho += sel.getText()
        return t

    def indice(self, ctx):
        """Índice de v@i: literal, nome ou (expressão). Devolve (tipo, valor constante)."""
        if ctx.INT_LIT():
            v = int(ctx.INT_LIT().getText()) * (-1 if ctx.MENOS() else 1)
            ctx.const = v
            return INTEIRO, v
        if ctx.ID():
            s = self.usar_nome(ctx.ID().getSymbol())
            ctx.simbolo = s
            if s is None:
                ctx.const = None
                return ERRO, None
            ctx.const = s.valor if s.categoria == 'const' else None
            return s.tipo, ctx.const
        t = self.expr(ctx.expr())
        ctx.const = ctx.expr().const
        return t, ctx.const

    @staticmethod
    def lvalue(ctx):
        """Se a expressão for só um nome (com @ e :), devolve o nó 'posfixa'."""
        c = ctx
        while True:
            if isinstance(c, P.PosfixaContext):
                return c if c.primaria().ID() is not None else None
            if c.getChildCount() != 1:
                return None
            c = c.getChild(0)
            if not hasattr(c, 'getChildCount'):
                return None

    # ============================================== chamadas (itens III e V)
    def chamada(self, ctx, em_expressao):
        """Regras S25 e S26: chamada de receita ou de nativa, nome[argumentos]."""
        tok = ctx.ID().getSymbol()
        nome = tok.text
        args = ctx.argumento()
        tipos_args = [self.expr(a.expr()) for a in args]
        ctx.nativa = nome if nome in NATIVAS else None
        for a in args:
            a.casas = int(a.INT_LIT().getText()) if a.COM() else None
        if ctx.nativa:
            t = self.nativa(ctx, nome, args, tipos_args)
        else:
            s = self.buscar(nome)
            ctx.simbolo = s
            if s is None:
                dica = DICA_CHAMADA.get(nome.lower())
                self.erro(tok, f"a receita '{nome}' não foi declarada"
                               + (f": a nativa da Quipo é {dica}[...]" if dica else ""))
                t = ERRO
            elif s.categoria != 'receita':
                if isinstance(s.tipo, T.Fileira):
                    self.erro(tok, f"posição de fileira usa '@': escreva {nome}@índice")
                else:
                    self.erro(tok, f"'{nome}' não é uma receita")
                t = ERRO
            else:
                t = self.argumentos_receita(s, ctx, args, tipos_args)
        if em_expressao and t is VAZIO:                                  # S26
            self.erro(tok, f"'{nome}' não devolve valor e não pode ser usada numa expressão")
            t = ERRO
        ctx.tipo = t
        return t

    def argumentos_receita(self, s, ctx, args, tipos_args):
        """Regra S25: quantidade e tipo dos argumentos; fileira/ficha por referência."""
        self.sem_casas(s.nome, args)
        params = s.tipo.parametros
        if len(args) != len(params):
            self.erro(ctx.start, f"a receita '{s.nome}' espera {len(params)} argumento(s), "
                                 f"mas recebeu {len(args)}")
            return s.tipo.retorno
        for i, ((pn, pt), a, ta) in enumerate(zip(params, args, tipos_args), 1):
            if pt is ERRO or ta is ERRO:
                continue
            if isinstance(pt, (T.Fileira, T.Ficha)):
                if self.lvalue(a.expr()) is None:
                    self.erro(a.start, f"o argumento {i} de '{s.nome}' ({pn}) é passado por "
                                       f"referência: precisa ser uma variável, posição ou campo")
                elif not T.mesmo_tipo(pt, ta):
                    self.erro(a.start, f"o argumento {i} de '{s.nome}' precisa ser {pt}, "
                                       f"mas é {ta}")
            else:
                self.armazenar(pt, a.expr(), ta, f"o parâmetro '{pn}' de '{s.nome}'")
        return s.tipo.retorno

    def sem_casas(self, nome, args):
        for a in args:
            if a.casas is not None:
                self.erro(a.COM().getSymbol(), f"'com ... casas' só pode ser usado em mostre e "
                                               f"exiba, não em '{nome}'")

    def nativa(self, ctx, nome, args, tipos_args):
        """Regra S27: argumentos e tipo do resultado de cada função nativa (item III)."""
        tok = ctx.ID().getSymbol()

        def aridade(k):
            if len(args) != k:
                self.erro(tok, f"'{nome}' espera {k} argumento(s), mas recebeu {len(args)}")
                return False
            return True

        if nome in ('mostre', 'exiba'):                                  # saída
            for a, ta in zip(args, tipos_args):
                if ta is ERRO:
                    continue
                if not ta.escalar:
                    self.erro(a.start, f"'{nome}' só escreve valores básicos, não {ta}")
                if a.casas is not None:
                    if not T.numerico(ta):
                        self.erro(a.COM().getSymbol(), f"'com ... casas' só se aplica a números, "
                                                       f"não a {ta}")
                    if a.casas > 10:
                        self.erro(a.INT_LIT().getSymbol(), "o número de casas vai de 0 a 10")
            return VAZIO
        self.sem_casas(nome, args)
        if nome in ('pegue_inteiro', 'pegue_real', 'pegue_texto', 'acabou'):   # entrada
            aridade(0)
            return {'pegue_inteiro': INTEIRO, 'pegue_real': REAL,
                    'pegue_texto': TEXTO, 'acabou': LOGICO}[nome]
        if not aridade(1):
            return ERRO
        ta, a = tipos_args[0], args[0]
        if ta is ERRO:
            return ERRO
        if nome in REDUCOES or nome in ('tamanho', 'primeiro_indice', 'ultimo_indice'):
            if not isinstance(ta, T.Fileira):
                self.erro(a.start, f"'{nome}' recebe uma fileira, mas recebeu {ta}")
                return ERRO
            if nome not in REDUCOES:                 # tamanho e índices: valor conhecido
                ctx.valor_nativo = {'tamanho': ta.tamanho, 'primeiro_indice': ta.lo,
                                    'ultimo_indice': ta.hi}[nome]
                return INTEIRO
            if self.lvalue(a.expr()) is None:
                self.erro(a.start, f"'{nome}' recebe uma fileira (variável, posição ou campo), "
                                   f"sem parênteses")
                return ERRO
            if not T.numerico(ta.elemento):
                self.erro(a.start, f"'{nome}' só se aplica a fileira de números, não de "
                                   f"{ta.elemento}")
                return ERRO
            return REAL if nome == 'media_de' else T.base(ta.elemento)
        if nome == 'comprimento':
            if T.base(ta) is not TEXTO:
                self.erro(a.start, f"'comprimento' recebe um texto, mas recebeu {ta}")
                return ERRO
            return INTEIRO
        if not T.numerico(ta):                       # raiz, absoluto, inteiro_de
            self.erro(a.start, f"'{nome}' recebe um número, mas recebeu {ta}")
            return ERRO
        if nome == 'raiz':
            return REAL
        if nome == 'absoluto':
            return T.base(ta)
        return INTEIRO

    # ===================================================== ITEM II: expressões
    # Cada método x_<Regra> tipa um nível da escada de precedência da gramática
    # e anota .tipo e .const no nó. Regras S15 a S18.
    def expr(self, ctx):
        t = getattr(self, 'x_' + type(ctx).__name__[:-len('Context')])(ctx)
        ctx.tipo = t
        if not hasattr(ctx, 'const'):
            ctx.const = None
        return t

    def _repassa(self, ctx, filho):
        """Nível sem operador: o nó tem o tipo e o valor do único filho."""
        t = self.expr(filho)
        ctx.const = filho.const
        return t

    def x_Expr(self, ctx):
        return self._repassa(ctx, ctx.ou())

    def x_Ou(self, ctx):
        return self._logica(ctx, ctx.e(), '.ou.')

    def x_E(self, ctx):
        return self._logica(ctx, ctx.nao(), '.e.')

    def _logica(self, ctx, filhos, op):
        """Regra S17: .e. e .ou. só com lógicos."""
        if len(filhos) == 1:
            return self._repassa(ctx, filhos[0])
        resultado = LOGICO
        for f in filhos:
            t = self.expr(f)
            if t is not ERRO and t is not LOGICO:
                self.erro(f.start, f"o operador '{op}' exige valores lógicos, mas recebeu {t}")
                resultado = ERRO
            elif t is ERRO:
                resultado = ERRO
        return resultado

    def x_Nao(self, ctx):
        """Regra S17: .nao. só com lógico."""
        if ctx.NAO() is None:
            return self._repassa(ctx, ctx.igualdade())
        t = self.expr(ctx.nao())
        if t is ERRO:
            return ERRO
        if t is not LOGICO:
            self.erro(ctx.start, f"'.nao.' exige um valor lógico, mas recebeu {t}")
            return ERRO
        return LOGICO

    def x_Igualdade(self, ctx):
        """Regra S16: = e ~= entre valores do mesmo tipo básico."""
        rs = ctx.relacional()
        if len(rs) == 1:
            return self._repassa(ctx, rs[0])
        a, b = self.expr(rs[0]), self.expr(rs[1])
        op = ctx.getChild(1).getSymbol()
        if ERRO in (a, b):
            return ERRO
        if not (a.escalar and b.escalar and
                ((T.numerico(a) and T.numerico(b)) or T.base(a) is T.base(b))):
            self.erro(op, f"'{op.text}' compara valores do mesmo tipo básico, "
                          f"mas recebeu {a} e {b}")
            return ERRO
        return LOGICO

    def x_Relacional(self, ctx):
        """Regra S16: < <= > >= entre números ou entre textos."""
        ads = ctx.aditiva()
        if len(ads) == 1:
            return self._repassa(ctx, ads[0])
        a, b = self.expr(ads[0]), self.expr(ads[1])
        op = ctx.getChild(1).getSymbol()
        if ERRO in (a, b):
            return ERRO
        if not ((T.numerico(a) and T.numerico(b)) or (a is TEXTO and b is TEXTO)):
            self.erro(op, f"'{op.text}' compara números com números ou textos com textos, "
                          f"mas recebeu {a} e {b}")
            return ERRO
        return LOGICO

    def x_Aditiva(self, ctx):
        return self._aritmetica(ctx, ctx.mult())

    def x_Mult(self, ctx):
        return self._aritmetica(ctx, ctx.unaria())

    def _aritmetica(self, ctx, filhos):
        """Regras S15 e S18: + - * / quociente resto, da esquerda para a direita,
        calculando o valor quando os dois lados são constantes."""
        t, c = self.expr(filhos[0]), filhos[0].const
        for k in range(1, len(filhos)):
            op = ctx.getChild(2 * k - 1).getSymbol()
            f = filhos[k]
            u, cu = self.expr(f), f.const
            if ERRO in (t, u):
                t, c = ERRO, None
                continue
            o = op.text
            if o in ('quociente', 'resto'):
                if not (T.inteiro(t) and T.inteiro(u)):
                    self.erro(op, f"'{o}' exige dois inteiros, mas recebeu {t} e {u}")
                    t, c = ERRO, None
                    continue
                novo = INTEIRO
            elif not (T.numerico(t) and T.numerico(u)):
                self.erro(op, f"'{o}' exige números, mas recebeu {t} e {u}")
                t, c = ERRO, None
                continue
            elif o == '/':
                novo = REAL
            else:
                novo = INTEIRO if (T.inteiro(t) and T.inteiro(u)) else REAL
            if o in ('/', 'quociente', 'resto') and cu == 0:
                cu = None                    # S18: divisão por zero vira erro de execução
            c = _calcula(o, c, cu, novo) if c is not None and cu is not None else None
            t = novo
        ctx.const = c
        return t

    def x_Unaria(self, ctx):
        """Regra S15: '-' unário só com número."""
        if ctx.MENOS() is None:
            return self._repassa(ctx, ctx.potencia())
        t = self.expr(ctx.unaria())
        if t is ERRO:
            return ERRO
        if not T.numerico(t):
            self.erro(ctx.start, f"o '-' unário exige um número, mas recebeu {t}")
            return ERRO
        c = ctx.unaria().const
        if c is not None:
            ctx.const = _inteiro32(-c) if T.inteiro(t) else -c
        return T.base(t)

    def x_Potencia(self, ctx):
        """Regras S15 e S18: base ^ expoente (expoente negativo inteiro: erro de execução)."""
        b = self.expr(ctx.posfixa())
        if ctx.POT() is None:
            ctx.const = ctx.posfixa().const
            return b
        e = self.expr(ctx.unaria())
        if ERRO in (b, e):
            return ERRO
        if not (T.numerico(b) and T.numerico(e)):
            self.erro(ctx.POT().getSymbol(), f"'^' exige números, mas recebeu {b} e {e}")
            return ERRO
        cb, ce = ctx.posfixa().const, ctx.unaria().const
        if T.inteiro(b) and T.inteiro(e):
            if cb is not None and ce is not None and 0 <= ce <= 64:
                ctx.const = _inteiro32(cb ** ce)
            return INTEIRO
        if cb is not None and ce is not None:
            try:
                ctx.const = float(cb) ** float(ce)
                if isinstance(ctx.const, complex):
                    ctx.const = None
            except (OverflowError, ZeroDivisionError):
                ctx.const = None
        return REAL

    def x_Posfixa(self, ctx):
        """Primária seguida de @ e : (regra S14: só sobre variáveis)."""
        prim = ctx.primaria()
        t = self.expr(prim)
        sels = ctx.seletor()
        if not sels:
            ctx.const = prim.const
            return t
        if prim.ID() is None:
            self.erro(sels[0].start, "'@' e ':' só podem ser aplicados a variáveis")
            return ERRO
        return self.seletores(t, sels, prim.ID().getText())

    def x_Primaria(self, ctx):
        """Literais, chamada, nome ou (expressão)."""
        if ctx.INT_LIT():
            ctx.const = int(ctx.INT_LIT().getText())
            return INTEIRO
        if ctx.REAL_LIT():
            ctx.const = float(ctx.REAL_LIT().getText())
            return REAL
        if ctx.TEXTO_LIT():
            return TEXTO
        if ctx.VERDADE() or ctx.MENTIRA():
            ctx.const = ctx.VERDADE() is not None
            return LOGICO
        if ctx.chamada():
            t = self.chamada(ctx.chamada(), em_expressao=True)
            ctx.const = getattr(ctx.chamada(), 'const', None)
            return t
        if ctx.ID():
            s = self.usar_nome(ctx.ID().getSymbol())
            ctx.simbolo = s
            if s is None:
                return ERRO
            if s.categoria == 'const':
                ctx.const = s.valor
            return s.tipo
        return self._repassa(ctx, ctx.expr())


# ===================================================== expressões constantes
def _inteiro32(v):
    """Ajusta um inteiro a 32 bits com sinal (como acontece na execução)."""
    v &= 0xFFFFFFFF
    return v - 2**32 if v >= 2**31 else v


def _quociente(a, b):
    """Divisão inteira truncando em direção a zero."""
    q = abs(a) // abs(b)
    return q if (a >= 0) == (b >= 0) else -q


def _calcula(op, a, b, tipo):
    """Valor de 'a op b' calculado na compilação."""
    if op == '+': v = a + b
    elif op == '-': v = a - b
    elif op == '*': v = a * b
    elif op == '/': v = a / b
    elif op == 'quociente': v = _quociente(a, b)
    else: v = a - _quociente(a, b) * b               # resto: sinal do dividendo
    return _inteiro32(int(v)) if tipo is INTEIRO else float(v)
