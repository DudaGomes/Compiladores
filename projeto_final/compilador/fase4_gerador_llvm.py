"""Quipo — tradução da árvore sintática anotada para LLVM IR.

Roda depois da análise semântica, só quando não há erros, e usa as anotações
que ela deixou nos nós (ctx.t, ctx.est, ctx.sim, ctx.rec, ...).

Representação dos tipos na IR:
    inteiro -> i32        real -> double       lógico -> i1       texto -> i8*
    tipo com faixa -> a representação do tipo-base
    ficha -> %"ficha.Nome" (struct com um campo por campo da ficha)
    fileira A até B de T -> [B-A+1 x T]
    parâmetro fileira -> { T*, i32 primeiro, i32 último } (descritor, por valor)
Fichas e parâmetros muda chegam por ponteiro. Toda receita recebe, como
último parâmetro, a linha da chamada (para as mensagens de exige e de
"terminou sem devolva").
"""
import re

from llvmlite import ir

from QuipoParser import QuipoParser as P
from fase3_semantica import posfixa_sozinha, regras, tokens, depois_de, Analisador
from tipos import INTEIRO, LOGICO, REAL, TEXTO, Faixa, Ficha, Fileira, base, normaliza

I1, I8, I32, I64, F64, VOID = ir.IntType(1), ir.IntType(8), ir.IntType(32), ir.IntType(64), ir.DoubleType(), ir.VoidType()
PTR8, PI32, PF64 = I8.as_pointer(), I32.as_pointer(), F64.as_pointer()

# funções da biblioteca de execução (ambiente_execucao.c): nome -> (retorno, parâmetros)
RUNTIME = {
    "qp_erro": (VOID, [I32, PTR8]),
    "qp_erro_estouro": (VOID, [I32]),
    "qp_erro_divisao": (VOID, [I32]),
    "qp_erro_exige": (VOID, [I32, PTR8]),
    "qp_erro_garante": (VOID, [I32, PTR8]),
    "qp_erro_sem_devolva": (VOID, [I32, PTR8]),
    "qp_confere_inteiro": (I32, [I32, I32, I32, PTR8, I32]),
    "qp_confere_real": (F64, [F64, F64, F64, PTR8, I32]),
    "qp_indice": (I32, [I32, I32, I32, PTR8, I32]),
    "qp_confere_fatia": (VOID, [I32, I32, I32, I32, PTR8, I32]),
    "qp_quociente": (I32, [I32, I32, I32]),
    "qp_resto": (I32, [I32, I32, I32]),
    "qp_potencia_inteiro": (I32, [I32, I32, I32]),
    "qp_potencia_real": (F64, [F64, F64, I32]),
    "qp_raiz": (F64, [F64, I32]),
    "qp_absoluto": (I32, [I32, I32]),
    "fabs": (F64, [F64]),
    "qp_inteiro_de": (I32, [F64, I32]),
    "qp_arredonde": (I32, [F64, I32]),
    "qp_tamanho_texto": (I32, [PTR8]),
    "qp_compara_texto": (I32, [PTR8, PTR8]),
    "qp_mostra_inteiro": (VOID, [I32]),
    "qp_mostra_real": (VOID, [F64, I32]),
    "qp_mostra_texto": (VOID, [PTR8]),
    "qp_mostra_logico": (VOID, [I8]),
    "qp_nova_linha": (VOID, []),
    "qp_acabou": (I8, []),
    "qp_pegue_inteiro": (I32, [I32]),
    "qp_pegue_real": (F64, [I32]),
    "qp_pegue_texto": (PTR8, [I32]),
    "qp_fim": (VOID, []),
    "qp_aloca": (PTR8, [I64]),
    "free": (VOID, [PTR8]),
    "qp_confere_pilha": (VOID, []),
}
for _op in ("soma", "produto", "maior", "menor"):
    RUNTIME[f"qp_{_op}_inteiro"] = (I32, [PI32, I32, I32])
    RUNTIME[f"qp_{_op}_real"] = (F64, [PF64, I32, I32])
RUNTIME["qp_media_inteiro"] = (F64, [PI32, I32, I32])
RUNTIME["qp_media_real"] = (F64, [PF64, I32, I32])

# Variáveis locais de uma receita ficam na pilha (alloca) até somarem este tamanho;
# as que passam disso vão para o heap (qp_aloca no início, free antes de cada ret).
LIMITE_PILHA = 64 * 1024

COMPARACAO = {P.IGUAL: "==", P.DIFERENTE: "!=", P.MENOR: "<", P.MENOR_IG: "<=", P.MAIOR: ">", P.MAIOR_IG: ">="}


def tamanho_bytes(t):
    """Tamanho aproximado (para cima) de um tipo LLVM em bytes."""
    if isinstance(t, ir.ArrayType):
        return t.count * tamanho_bytes(t.element)
    if isinstance(t, (ir.LiteralStructType, ir.IdentifiedStructType)):
        return sum(max(tamanho_bytes(e), 8) for e in t.elements)
    if isinstance(t, ir.IntType):
        return max(1, t.width // 8)
    return 8                                   # double e ponteiros


def nome_ir(nome):
    return re.sub(r"[^a-z0-9_]", "_", normaliza(nome))


class Ponteiro:
    """Lugar de um valor escalar ou de uma ficha."""
    def __init__(self, ptr):
        self.ptr = ptr


class Vista:
    """Lugar de uma fileira: ponteiro para o primeiro elemento e a faixa de índices."""
    def __init__(self, p0, lo, hi):
        self.p0, self.lo, self.hi = p0, lo, hi


class Gerador:
    def __init__(self):
        self.m = ir.Module(name="quipo", context=ir.Context())
        self.textos = {}
        self.funcoes = {}
        self.fichas = {}
        self.saidas = []          # blocos de saída dos laços abertos (para basta)
        self.rec = None
        self.garante = None
        self.devolvido = None
        self.linha_chamada = None
        self.na_pilha = 0         # bytes de locais da função atual já postos na pilha
        self.no_heap = []         # locais da função atual postos no heap (liberados em cada ret)

    # ------------------------------------------------------------ apoio

    def rt(self, nome):
        if nome not in self.funcoes:
            ret, args = RUNTIME[nome]
            f = ir.Function(self.m, ir.FunctionType(ret, args), nome)
            if nome.startswith("qp_erro"):
                f.attributes.add("noreturn")
            self.funcoes[nome] = f
        return self.funcoes[nome]

    def chama(self, nome, *args):
        return self.b.call(self.rt(nome), list(args))

    def texto(self, s):
        """Ponteiro i8* para uma constante de texto (UTF-8, terminada em 0)."""
        if s not in self.textos:
            dados = bytearray(s.encode("utf-8")) + b"\0"
            tipo = ir.ArrayType(I8, len(dados))
            g = ir.GlobalVariable(self.m, tipo, self.m.get_unique_name(".texto"))
            g.global_constant = True
            g.linkage = "private"
            g.initializer = ir.Constant(tipo, dados)
            self.textos[s] = g.gep([ir.Constant(I32, 0), ir.Constant(I32, 0)])
        return self.textos[s]

    def lt(self, t):
        """Tipo LLVM de um tipo Quipo."""
        t = base(t)
        if t is INTEIRO:
            return I32
        if t is REAL:
            return F64
        if t is LOGICO:
            return I1
        if t is TEXTO:
            return PTR8
        if isinstance(t, Ficha):
            if t not in self.fichas:
                st = self.m.context.get_identified_type("ficha." + nome_ir(t.nome))
                self.fichas[t] = st
                campos = sorted(t.campos.values(), key=lambda c: c[2])
                st.set_body(*[self.lt(c[1]) for c in campos])
            return self.fichas[t]
        if isinstance(t, Fileira):
            if t.tem_faixa:
                return ir.ArrayType(self.lt(t.elem), t.hi - t.lo + 1)
            return self.descritor(t.elem)
        raise AssertionError(t)

    def descritor(self, elem):
        return ir.LiteralStructType([self.lt(elem).as_pointer(), I32, I32])

    def const(self, t, v):
        b = base(t)
        if b is INTEIRO:
            return ir.Constant(I32, int(v))
        if b is REAL:
            return ir.Constant(F64, float(v))
        if b is LOGICO:
            return ir.Constant(I1, 1 if v else 0)
        return self.texto(v)

    def bloco_novo(self, nome):
        return self.fn.append_basic_block(nome)

    def segue_em(self, bloco):
        # um bloco ainda vazio vai para o fim da função: a IR sai na ordem do código-fonte
        if not bloco.instructions:
            self.fn.blocks.remove(bloco)
            self.fn.blocks.append(bloco)
        self.b.position_at_end(bloco)

    def terminado(self):
        return self.b.block.is_terminated

    def depois_de_salto(self):
        """Depois de ret/br incondicional, o resto do bloco Quipo vai para um bloco inalcançável."""
        self.segue_em(self.bloco_novo("inalcancavel"))

    def falha_se(self, cond, funcao, *args):
        erro, ok = self.bloco_novo("erro"), self.bloco_novo("ok")
        self.b.cbranch(cond, erro, ok)
        self.segue_em(erro)
        self.chama(funcao, *args)
        self.b.unreachable()
        self.segue_em(ok)

    def local(self, tipo, nome):
        """Espaço de uma variável local, reservado no bloco de entrada (uma vez por chamada,
        mesmo que a declaração esteja dentro de um laço). Enquanto as locais da função somam
        até LIMITE_PILHA, ficam na pilha (alloca); as que passam disso (fileiras grandes) vão
        para o heap, para que cada chamada gaste pouca pilha e a recursão possa ir fundo.
        O que vai para o heap é liberado em cada saída da função (ver devolve)."""
        tamanho = tamanho_bytes(tipo)
        if self.na_pilha + tamanho <= LIMITE_PILHA:
            self.na_pilha += tamanho
            return self.ba.alloca(tipo, name=nome)
        bruto = self.ba.call(self.rt("qp_aloca"), [ir.Constant(I64, tamanho)], name=nome + ".heap")
        self.no_heap.append(bruto)
        return self.ba.bitcast(bruto, tipo.as_pointer(), name=nome)

    def devolve(self, valor=None):
        """Sai da função atual (ret): antes, libera as locais que foram para o heap."""
        for bruto in self.no_heap:
            self.chama("free", bruto)
        if valor is None:
            self.b.ret_void()
        else:
            self.b.ret(valor)

    def nova_funcao(self, fn):
        self.fn = fn
        entrada = fn.append_basic_block("entrada")
        inicio = fn.append_basic_block("inicio")
        self.ba = ir.IRBuilder(entrada)
        self.b = ir.IRBuilder(inicio)
        self.inicio = inicio
        self.na_pilha, self.no_heap = 0, []

    def fecha_funcao(self):
        self.ba.branch(self.inicio)

    @staticmethod
    def L(n):
        return ir.Constant(I32, n)

    # ------------------------------------------------------------ programa

    def programa(self, ctx):
        main = ir.Function(self.m, ir.FunctionType(I32, []), "main")
        self.nova_funcao(main)
        for item in ctx.item():
            filho = regras(item)[0]
            if isinstance(filho, P.DeclReceitaContext):
                self.receita(filho)
            elif isinstance(filho, P.SentencaContext):
                self.sentenca(filho)
        self.chama("qp_fim")
        self.devolve(ir.Constant(I32, 0))
        self.fecha_funcao()
        return self.m

    # ------------------------------------------------------------ receitas

    def tipo_param(self, p):
        if isinstance(p.tipo, Fileira):
            return self.descritor(p.tipo.elem)
        if isinstance(p.tipo, Ficha):
            return self.lt(p.tipo).as_pointer()
        if p.muda:
            return self.lt(p.tipo).as_pointer()
        return self.lt(p.tipo)

    def receita(self, ctx):
        rec = ctx.rec
        tipos = [self.tipo_param(p) for p in rec.params] + [I32]
        ret = self.lt(rec.retorno) if rec.retorno is not None else VOID
        fn = ir.Function(self.m, ir.FunctionType(ret, tipos), self.m.get_unique_name("qr_" + nome_ir(rec.nome)))
        rec.ir = fn
        salvo = (self.fn, self.ba, self.b, self.inicio, self.saidas, self.rec, self.garante,
                 self.devolvido, self.linha_chamada, self.na_pilha, self.no_heap)
        self.nova_funcao(fn)
        self.saidas, self.rec = [], rec
        self.chama("qp_confere_pilha")        # recursão sem fim: para com "pilha esgotada"
        for p, a in zip(rec.params, fn.args):
            a.name = nome_ir(p.nome)
            if isinstance(p.tipo, (Fileira, Ficha)) or p.muda:
                p.ir = a
            else:
                p.ir = self.local(self.lt(p.tipo), nome_ir(p.nome) + ".copia")
                self.b.store(a, p.ir)
        self.linha_chamada = fn.args[-1]
        self.linha_chamada.name = "linha_chamada"
        nome = self.texto(rec.nome)
        self.devolvido = self.local(ret, "devolvido") if rec.retorno is not None else None
        self.garante = depois_de(ctx, P.GARANTE)
        exige = depois_de(ctx, P.EXIGE)
        if exige is not None:
            self.falha_se(self.b.not_(self.val(exige)), "qp_erro_exige", self.linha_chamada, nome)
        self.bloco(ctx.bloco())
        if not self.terminado():
            if rec.retorno is not None:
                self.chama("qp_erro_sem_devolva", self.linha_chamada, nome)
                self.b.unreachable()
            else:
                self.devolve()
        self.fecha_funcao()
        (self.fn, self.ba, self.b, self.inicio, self.saidas, self.rec, self.garante,
         self.devolvido, self.linha_chamada, self.na_pilha, self.no_heap) = salvo

    # ------------------------------------------------------------ sentenças

    def bloco(self, ctx):
        for s in ctx.sentenca():
            self.sentenca(s)

    def sentenca(self, ctx):
        s = regras(ctx)[0]
        {
            P.DeclaracaoContext: self.declaracao,
            P.AtribuicaoContext: self.atribuicao,
            P.ChamadaContext: self.chamada,
            P.CondicionalContext: self.condicional,
            P.ConformeContext: self.conforme,
            P.DuranteContext: self.durante,
            P.ConteContext: self.conte,
            P.InterrupcaoContext: self.interrupcao,
            P.RetornoContext: self.retorno,
        }[type(s)](s)

    def declaracao(self, ctx):
        sim = ctx.sim
        tipo = self.lt(sim.tipo)
        if sim.glob:
            g = ir.GlobalVariable(self.m, tipo, self.m.get_unique_name("qg_" + nome_ir(sim.nome)))
            g.initializer = ir.Constant(tipo, None)
            sim.ir = g
        else:
            sim.ir = self.local(tipo, nome_ir(sim.nome))
        if ctx.expr() is not None:
            self.guarda(sim.ir, ctx.expr(), sim.tipo, ctx.start.line)
        else:
            self.inicializa(sim.ir, sim.tipo)

    def inicializa(self, ptr, t):
        """Valor inicial do tipo: 0, 0.0, "", mentira, ou o limite inferior da faixa."""
        if isinstance(t, Faixa):
            self.b.store(self.const(t, t.lo), ptr)
        elif isinstance(t, Ficha):
            for (_, tc, i) in t.campos.values():
                self.inicializa(self.b.gep(ptr, [self.L(0), self.L(i)]), tc)
        elif isinstance(t, Fileira):
            n = t.hi - t.lo + 1
            antes = self.b.block
            cond, corpo, fim = self.bloco_novo("ini.cond"), self.bloco_novo("ini.corpo"), self.bloco_novo("ini.fim")
            self.b.branch(cond)
            self.segue_em(cond)
            i = self.b.phi(I32, "i")
            i.add_incoming(self.L(0), antes)
            self.b.cbranch(self.b.icmp_signed("<", i, self.L(n)), corpo, fim)
            self.segue_em(corpo)
            self.inicializa(self.b.gep(ptr, [self.L(0), i]), t.elem)
            i.add_incoming(self.b.add(i, self.L(1)), self.b.block)
            self.b.branch(cond)
            self.segue_em(fim)
        else:
            self.b.store(self.const(t, "" if t is TEXTO else 0), ptr)

    def guarda(self, ptr, expr, tdest, linha):
        if isinstance(tdest, Ficha):
            origem, _ = self.lugar_expr(expr)
            self.b.store(self.b.load(origem.ptr), ptr)
        else:
            self.b.store(self.valor_para(expr, tdest, linha), ptr)

    def valor_para(self, expr, tdest, linha):
        """Valor da expressão convertido para tdest (inteiro->real e conferência de faixa)."""
        if expr.est is not None:
            return self.const(tdest, expr.est)      # já conferido na compilação
        return self.converte(self.val(expr), expr.t, tdest, linha)

    def converte(self, v, torig, tdest, linha):
        if base(tdest) is REAL and base(torig) is INTEIRO:
            v = self.b.sitofp(v, F64)
        if isinstance(tdest, Faixa) and torig is not tdest:
            if tdest.base is INTEIRO:
                v = self.chama("qp_confere_inteiro", v, self.L(tdest.lo), self.L(tdest.hi), self.texto(tdest.nome), self.L(linha))
            else:
                v = self.chama("qp_confere_real", v, ir.Constant(F64, float(tdest.lo)), ir.Constant(F64, float(tdest.hi)),
                               self.texto(tdest.nome), self.L(linha))
        return v

    def atribuicao(self, ctx):
        alvo = ctx.alvo()
        lugar, t = self.lugar(alvo.sim, alvo.seletor(), ctx.start.line)
        self.guarda(lugar.ptr, ctx.expr(), t, ctx.start.line)

    def condicional(self, ctx):
        blocos = ctx.bloco()
        c = self.val(ctx.expr())
        entao, senao, fim = self.bloco_novo("quando"), self.bloco_novo("contrario"), self.bloco_novo("fim.quando")
        self.b.cbranch(c, entao, senao)
        self.segue_em(entao)
        self.bloco(blocos[0])
        if not self.terminado():
            self.b.branch(fim)
        self.segue_em(senao)
        if ctx.condicional() is not None:
            self.condicional(ctx.condicional())
        elif len(blocos) > 1:
            self.bloco(blocos[1])
        if not self.terminado():
            self.b.branch(fim)
        self.segue_em(fim)

    def durante(self, ctx):
        cond = self.bloco_novo("durante.cond")
        self.b.branch(cond)
        self.segue_em(cond)
        c = self.val(ctx.expr())
        corpo, fim = self.bloco_novo("durante.corpo"), self.bloco_novo("durante.fim")
        self.b.cbranch(c, corpo, fim)
        self.segue_em(corpo)
        self.saidas.append(fim)
        self.bloco(ctx.bloco())
        self.saidas.pop()
        if not self.terminado():
            self.b.branch(cond)
        self.segue_em(fim)

    def conte(self, ctx):
        exprs = ctx.expr()
        sim = ctx.sim
        sim.ir = self.local(I32, nome_ir(sim.nome))
        inicio = self.valor_para(exprs[0], INTEIRO, ctx.start.line)
        final = self.valor_para(exprs[1], INTEIRO, ctx.start.line)   # calculado uma vez só
        self.b.store(inicio, sim.ir)
        cond, corpo, fim = self.bloco_novo("conte.cond"), self.bloco_novo("conte.corpo"), self.bloco_novo("conte.fim")
        self.b.branch(cond)
        self.segue_em(cond)
        i = self.b.load(sim.ir)
        self.b.cbranch(self.b.icmp_signed("<=" if ctx.passo > 0 else ">=", i, final), corpo, fim)
        self.segue_em(corpo)
        self.saidas.append(fim)
        self.bloco(ctx.bloco())
        self.saidas.pop()
        passo = self.bloco_novo("conte.passo")
        if not self.terminado():
            self.b.branch(passo)
        self.segue_em(passo)
        r = self.b.sadd_with_overflow(self.b.load(sim.ir), self.L(ctx.passo))
        continua = self.bloco_novo("conte.avanca")
        self.b.cbranch(self.b.extract_value(r, 1), fim, continua)   # o avanço nunca estoura: o laço termina
        self.segue_em(continua)
        self.b.store(self.b.extract_value(r, 0), sim.ir)
        self.b.branch(cond)
        self.segue_em(fim)

    def conforme(self, ctx):
        v = self.val(ctx.expr())
        fim = self.bloco_novo("fim.conforme")
        for ramo in ctx.ramo():
            corpo, prox = self.bloco_novo("sendo"), self.bloco_novo("sendo.prox")
            cond = ir.Constant(I1, 0)
            for (a, b) in ramo.intervalos:
                if a == b:
                    c = self.b.icmp_signed("==", v, self.L(a))
                else:
                    c = self.b.and_(self.b.icmp_signed(">=", v, self.L(a)), self.b.icmp_signed("<=", v, self.L(b)))
                cond = self.b.or_(cond, c)
            self.b.cbranch(cond, corpo, prox)
            self.segue_em(corpo)
            self.bloco(ramo.bloco())
            if not self.terminado():
                self.b.branch(fim)
            self.segue_em(prox)
        if ctx.CONTRARIO() is not None:
            self.bloco(ctx.bloco())
        if not self.terminado():
            self.b.branch(fim)
        self.segue_em(fim)

    def interrupcao(self, ctx):
        saida = self.saidas[-1]
        if ctx.expr() is not None:
            segue = self.bloco_novo("basta.nao")
            self.b.cbranch(self.val(ctx.expr()), saida, segue)
            self.segue_em(segue)
        else:
            self.b.branch(saida)
            self.depois_de_salto()

    def retorno(self, ctx):
        rec = self.rec
        linha = ctx.start.line
        if rec.retorno is None:
            self.devolve()
        else:
            v = self.valor_para(ctx.expr(), rec.retorno, linha)
            if self.garante is not None:
                self.b.store(v, self.devolvido)
                self.falha_se(self.b.not_(self.val(self.garante)), "qp_erro_garante", self.L(linha), self.texto(rec.nome))
            self.devolve(v)
        self.depois_de_salto()

    # ------------------------------------------------------------ chamadas

    def chamada(self, ctx):
        linha = ctx.start.line
        if ctx.nativa is not None:
            return self.nativa(ctx, ctx.nativa, ctx.argumento(), linha)
        rec = ctx.rec
        args = []
        for a, p in zip(ctx.argumento(), rec.params):
            e = a.expr(0)
            if isinstance(p.tipo, Fileira):
                vista, _ = self.lugar_expr(e)
                d = ir.Constant(self.descritor(p.tipo.elem), ir.Undefined)
                d = self.b.insert_value(d, vista.p0, 0)
                d = self.b.insert_value(d, vista.lo, 1)
                args.append(self.b.insert_value(d, vista.hi, 2))
            elif isinstance(p.tipo, Ficha) or p.muda:
                args.append(self.lugar_expr(e)[0].ptr)
            else:
                args.append(self.valor_para(e, p.tipo, linha))
        args.append(self.L(linha))
        return self.b.call(rec.ir, args)

    def tamanho_vista(self, v):
        return self.b.add(self.b.sub(v.hi, v.lo), self.L(1))

    def real(self, v, t):
        return self.b.sitofp(v, F64) if base(t) is INTEIRO else v

    def nativa(self, ctx, n, args, linha):
        L = self.L(linha)
        if n in ("mostre", "exiba"):
            # Como em toda chamada, primeiro todos os argumentos são calculados, da esquerda
            # para a direita; só depois algo é escrito. Assim um erro de execução num argumento
            # (ou uma receita que também escreve) não deixa uma linha pela metade.
            valores = [(base(a.expr(0).t), self.val(a.expr(0))) for a in args]
            for (t, v), casas in zip(valores, ctx.casas):
                if t is INTEIRO and casas is None:
                    self.chama("qp_mostra_inteiro", v)
                elif t in (INTEIRO, REAL):
                    self.chama("qp_mostra_real", self.real(v, t), self.L(2 if casas is None else casas))
                elif t is TEXTO:
                    self.chama("qp_mostra_texto", v)
                else:
                    self.chama("qp_mostra_logico", self.b.zext(v, I8))
            if n == "mostre":
                self.chama("qp_nova_linha")
            return None
        if n == "pegue_inteiro":
            return self.chama("qp_pegue_inteiro", L)
        if n == "pegue_real":
            return self.chama("qp_pegue_real", L)
        if n == "pegue_texto":
            return self.chama("qp_pegue_texto", L)
        if n == "acabou":
            return self.b.icmp_unsigned("!=", self.chama("qp_acabou"), ir.Constant(I8, 0))
        e = args[0].expr(0)
        if isinstance(e.t, Fileira):
            v, t = self.lugar_expr(e)
            if n == "tamanho":
                return self.tamanho_vista(v)
            if n == "primeiro_indice":
                return v.lo
            if n == "ultimo_indice":
                return v.hi
            sufixo = "inteiro" if base(t.elem) is INTEIRO else "real"
            return self.chama(f"qp_{n[:-3]}_{sufixo}", v.p0, self.tamanho_vista(v), L)
        x = self.val(e)
        if n == "tamanho":
            return self.chama("qp_tamanho_texto", x)
        if n == "raiz":
            return self.chama("qp_raiz", self.real(x, e.t), L)
        if n == "absoluto":
            return self.chama("qp_absoluto", x, L) if base(e.t) is INTEIRO else self.chama("fabs", x)
        return self.chama("qp_" + n, self.real(x, e.t), L)          # inteiro_de, arredonde

    # ------------------------------------------------------------ lugares (fileiras, posições, campos)

    def lugar_inicial(self, sim):
        t = sim.tipo
        if isinstance(t, Fileira):
            if sim.tipo_sim == "param":
                d = sim.ir
                return Vista(self.b.extract_value(d, 0), self.b.extract_value(d, 1), self.b.extract_value(d, 2))
            return Vista(self.b.gep(sim.ir, [self.L(0), self.L(0)]), self.L(t.lo), self.L(t.hi))
        return Ponteiro(sim.ir)

    def lugar(self, sim, seletores, linha):
        lugar, t = self.lugar_inicial(sim), sim.tipo
        for s in seletores:
            lugar, t = self.aplica(lugar, t, s, linha)
        return lugar, t

    def lugar_expr(self, expr):
        pf = posfixa_sozinha(expr)
        prim = pf.primaria()
        if prim.ID() is None:                          # (expr) entre parênteses
            return self.lugar_expr(prim.expr())
        return self.lugar(prim.sim, pf.seletor(), pf.start.line)

    def indice(self, s):
        if s.est is not None:
            return self.L(s.est)
        if isinstance(s, P.IndiceExprContext):
            return self.val(s.expr())
        v = self.b.load(s.sim.ir)
        if isinstance(s, P.IndiceNomeNegativoContext):
            v = self.negativo_inteiro(v, s.start.line)
        return v

    def aplica(self, lugar, t, s, linha):
        if isinstance(s, P.CampoFichaContext):
            tc = next(c[1] for c in t.campos.values() if c[2] == s.posicao)
            ptr = self.b.gep(lugar.ptr, [self.L(0), self.L(s.posicao)])
            if isinstance(tc, Fileira):
                return Vista(self.b.gep(ptr, [self.L(0), self.L(0)]), self.L(tc.lo), self.L(tc.hi)), tc
            return Ponteiro(ptr), tc
        nome = self.texto(s.nome_base)
        if isinstance(s, P.FatiaContext):
            ea, eb = s.expr(0), s.expr(1)
            a, b = self.valor_para(ea, INTEIRO, linha), self.valor_para(eb, INTEIRO, linha)
            if not (ea.est is not None and eb.est is not None and t.tem_faixa):
                self.chama("qp_confere_fatia", a, b, lugar.lo, lugar.hi, nome, self.L(linha))
            p0 = self.b.gep(lugar.p0, [self.b.sub(a, lugar.lo)])
            return Vista(p0, a, b), Fileira(t.elem)
        i = self.indice(s)
        if s.est is not None and t.tem_faixa:
            pos = self.L(s.est - t.lo)                 # conferido na compilação
        else:
            pos = self.chama("qp_indice", i, lugar.lo, lugar.hi, nome, self.L(linha))
        return Ponteiro(self.b.gep(lugar.p0, [pos])), t.elem

    # ------------------------------------------------------------ expressões

    def val(self, ctx):
        """Valor de uma expressão escalar (ou de uma ficha, como struct)."""
        if ctx.est is not None:
            return self.const(ctx.t, ctx.est)
        return {
            P.ExprContext: self.v_passa,
            P.OuContext: self.v_logica,
            P.EContext: self.v_logica,
            P.NaoContext: self.v_nao,
            P.IgualdadeContext: self.v_comparacao,
            P.RelacionalContext: self.v_comparacao,
            P.AditivaContext: self.v_aritmetica,
            P.MultContext: self.v_aritmetica,
            P.UnariaContext: self.v_unaria,
            P.PotenciaContext: self.v_potencia,
            P.PosfixaContext: self.v_posfixa,
            P.PrimariaContext: self.v_primaria,
        }[type(ctx)](ctx)

    def v_passa(self, ctx):
        return self.val(regras(ctx)[0])

    def v_logica(self, ctx):
        ops = regras(ctx)
        ou = isinstance(ctx, P.OuContext)
        r = self.val(ops[0])
        for o in ops[1:]:
            antes = self.b.block
            direita, fim = self.bloco_novo("ou.dir" if ou else "e.dir"), self.bloco_novo("ou.fim" if ou else "e.fim")
            if ou:
                self.b.cbranch(r, fim, direita)          # curto-circuito
            else:
                self.b.cbranch(r, direita, fim)
            self.segue_em(direita)
            d = self.val(o)
            fim_dir = self.b.block
            self.b.branch(fim)
            self.segue_em(fim)
            phi = self.b.phi(I1)
            phi.add_incoming(ir.Constant(I1, 1 if ou else 0), antes)
            phi.add_incoming(d, fim_dir)
            r = phi
        return r

    def v_nao(self, ctx):
        if ctx.OP_NAO() is None:
            return self.val(regras(ctx)[0])
        return self.b.not_(self.val(ctx.nao()))

    def v_comparacao(self, ctx):
        ops = regras(ctx)
        if len(ops) == 1:
            return self.val(ops[0])
        op = COMPARACAO[tokens(ctx)[0].type]
        a, b = self.val(ops[0]), self.val(ops[1])
        ta, tb = base(ops[0].t), base(ops[1].t)
        if ta is TEXTO:
            return self.b.icmp_signed(op, self.chama("qp_compara_texto", a, b), self.L(0))
        if ta is LOGICO:
            return self.b.icmp_unsigned(op, a, b)
        if ta is INTEIRO and tb is INTEIRO:
            return self.b.icmp_signed(op, a, b)
        a, b = self.real(a, ta), self.real(b, tb)
        if op == "!=":
            return self.b.fcmp_unordered(op, a, b)
        return self.b.fcmp_ordered(op, a, b)

    def v_aritmetica(self, ctx):
        ops = regras(ctx)
        if len(ops) == 1:
            return self.val(ops[0])
        sinais = tokens(ctx)
        est, t = ops[0].est, base(ops[0].t)
        acc = None if est is not None else self.val(ops[0])
        for sinal, o in zip(sinais, ops[1:]):
            tb = base(o.t)
            if sinal.type in (P.QUOCIENTE, P.RESTO):
                r = INTEIRO
            elif sinal.type == P.BARRA:
                r = REAL
            else:
                r = INTEIRO if (t is INTEIRO and tb is INTEIRO) else REAL
            if est is not None and o.est is not None:      # parte estática: calculada aqui
                est, t = Analisador.calcula(sinal.type, est, o.est, r), r
                continue
            if est is not None:
                acc, est = self.const(t, est), None
            acc = self.binaria(sinal.type, acc, t, self.val(o), tb, sinal.line, o.est)
            t = r
        return self.const(t, est) if est is not None else acc

    def binaria(self, op, a, ta, b, tb, linha, b_est):
        L = self.L(linha)
        if op in (P.MAIS, P.MENOS, P.VEZES) and ta is INTEIRO and tb is INTEIRO:
            f = {P.MAIS: self.b.sadd_with_overflow, P.MENOS: self.b.ssub_with_overflow,
                 P.VEZES: self.b.smul_with_overflow}[op]
            r = f(a, b)
            self.falha_se(self.b.extract_value(r, 1), "qp_erro_estouro", L)
            return self.b.extract_value(r, 0)
        if op == P.QUOCIENTE:
            return self.chama("qp_quociente", a, b, L)
        if op == P.RESTO:
            return self.chama("qp_resto", a, b, L)
        a, b = self.real(a, ta), self.real(b, tb)
        if op == P.MAIS:
            return self.b.fadd(a, b)
        if op == P.MENOS:
            return self.b.fsub(a, b)
        if op == P.VEZES:
            return self.b.fmul(a, b)
        if b_est is None or b_est == 0:                    # P.BARRA
            self.falha_se(self.b.fcmp_ordered("==", b, ir.Constant(F64, 0.0)), "qp_erro_divisao", L)
        return self.b.fdiv(a, b)

    def negativo_inteiro(self, v, linha):
        r = self.b.ssub_with_overflow(self.L(0), v)
        self.falha_se(self.b.extract_value(r, 1), "qp_erro_estouro", self.L(linha))
        return self.b.extract_value(r, 0)

    def v_unaria(self, ctx):
        if ctx.MENOS() is None:
            return self.val(regras(ctx)[0])
        filho = ctx.unaria()
        v = self.val(filho)
        if base(filho.t) is INTEIRO:
            return self.negativo_inteiro(v, ctx.start.line)
        return self.b.fneg(v)

    def v_potencia(self, ctx):
        ops = regras(ctx)
        if len(ops) == 1:
            return self.val(ops[0])
        a, b = self.val(ops[0]), self.val(ops[1])
        ta, tb = base(ops[0].t), base(ops[1].t)
        L = self.L(ctx.start.line)
        if ta is INTEIRO and tb is INTEIRO:
            return self.chama("qp_potencia_inteiro", a, b, L)
        return self.chama("qp_potencia_real", self.real(a, ta), self.real(b, tb), L)

    def v_posfixa(self, ctx):
        if not ctx.seletor():
            return self.val(ctx.primaria())
        lugar, _ = self.lugar_expr(ctx)
        return self.b.load(lugar.ptr)

    def v_primaria(self, ctx):
        if ctx.DEVOLVIDO() is not None:
            return self.b.load(self.devolvido)
        if ctx.chamada() is not None:
            return self.chamada(ctx.chamada())
        if ctx.ID() is not None:
            return self.b.load(ctx.sim.ir)
        return self.val(ctx.expr())
