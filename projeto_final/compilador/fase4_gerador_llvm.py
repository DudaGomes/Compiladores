"""FASE 4: geração de código intermediário em LLVM IR (regras em docs/traducao.md).

Percorre a árvore já verificada e anotada pela fase 3 e escreve o programa em
LLVM IR (texto). O clang transforma esse IR num executável.

Representação dos dados (livro, seções 6.3 e 6.4; capítulo 7):
    inteiro ........... i32           real ............ double
    logico ............ i1            texto ........... ptr (string C em UTF-8)
    tipo com faixa .... o tipo-base   fileira A até B . [N x T], N = B - A + 1
    ficha Nome ........ %ficha.Nome.k = type { campos }
    variável global ... @g.nome.N (área estática)
    variável local .... alloca no registro de ativação da função (pilha)
    parâmetro ......... básico: por valor (copiado para uma alloca);
                        fileira e ficha: por referência (ptr)

O programa principal (sentenças do nível do arquivo) vira @main; cada receita
vira uma função @r.nome.N. As rotinas de apoio estão em ambiente_execucao.py.
"""
import struct
import unicodedata

from gerado.QuipoParser import QuipoParser as P

import ambiente_execucao as AE
import tipos as T
from fase1_lexica import decodificar_texto
from tipos import INTEIRO, LOGICO, REAL, TEXTO, VAZIO

LIMITE_PILHA = 65536     # fileira/ficha local com mais células que isso vai para o heap


def ty(t):
    """Tipo da Quipo -> tipo do LLVM."""
    t = T.base(t)
    if t is INTEIRO: return 'i32'
    if t is REAL: return 'double'
    if t is LOGICO: return 'i1'
    if t is TEXTO: return 'ptr'
    if isinstance(t, T.Fileira): return f'[{t.tamanho} x {ty(t.elemento)}]'
    if isinstance(t, T.Ficha): return t.nome_ir
    if t is VAZIO: return 'void'
    raise ValueError(f'tipo sem representação: {t}')


def ascii_nome(nome):
    """Nome da Quipo (pode ter acento) -> nome aceito no LLVM IR."""
    s = unicodedata.normalize('NFKD', nome).encode('ascii', 'ignore').decode()
    return ''.join(c if c.isalnum() or c == '_' else '_' for c in s) or 'x'


def real_ir(v):
    """Constante double no formato hexadecimal exato do LLVM."""
    return '0x%016X' % struct.unpack('<Q', struct.pack('<d', float(v)))[0]


def celulas(t):
    if isinstance(t, T.Fileira):
        return t.tamanho * celulas(t.elemento)
    if isinstance(t, T.Ficha):
        return sum(celulas(c) for c in t.campos.values())
    return 1


class GeradorLLVM:
    def __init__(self):
        self.cadeias = {}            # texto -> nome da constante global (@.txt.N)
        self.usados = set()          # rotinas do ambiente de execução usadas
        self.reducoes = set()        # (redução, tipo do elemento)
        self.n = 0                   # contador para nomes únicos
        self.globais = []
        self.fichas = []

    # ============================================================ utilidades
    def numero(self):
        self.n += 1
        return self.n

    def novo(self, prefixo):
        """Novo rótulo de bloco básico, ex.: 'durante.cond.12'."""
        return f'{prefixo}.{self.numero()}'

    def temp(self):
        """Novo registrador temporário, ex.: '%t13'."""
        return f'%t{self.numero()}'

    def cadeia(self, texto):
        """Nome da constante global que guarda um texto (uma por texto distinto)."""
        if texto not in self.cadeias:
            self.cadeias[texto] = f'@.txt.{len(self.cadeias)}'
        return self.cadeias[texto]

    def usar(self, rotina):
        """Marca uma rotina do ambiente de execução como usada e devolve seu nome."""
        self.usados.add(rotina)
        return f'@__qp_{rotina}'

    def emitir(self, instr):
        """Acrescenta uma instrução ao bloco básico atual."""
        if self.terminado:                     # código depois de 'basta'/'devolva'
            self.rotulo(self.novo('inalcancavel'))
        self.corpo.append('  ' + instr)

    def terminar(self, instr):
        """Fecha o bloco básico atual com br, ret ou unreachable."""
        if not self.terminado:
            if instr.startswith('ret'):
                for reg in self.no_heap:
                    self.corpo.append(f'  call void @free(ptr {reg})')
            self.corpo.append('  ' + instr)
            self.terminado = True

    def rotulo(self, nome):
        """Começa um novo bloco básico (antes, salta para ele se o atual está aberto)."""
        if not self.terminado:
            self.corpo.append(f'  br label %{nome}')
        self.corpo.append(f'{nome}:')
        self.terminado = False

    def alocar(self, t, nome):
        """Espaço para uma variável local, no início da função."""
        reg = f'%v.{ascii_nome(nome)}.{self.numero()}'
        if celulas(t) > LIMITE_PILHA:
            # variável grande: fica no heap (malloc no início, free em cada 'ret')
            p, n = f'{reg}.tam', f'{reg}.bytes'
            self.alocacoes += [f'  {p} = getelementptr {ty(t)}, ptr null, i32 1',
                               f'  {n} = ptrtoint ptr {p} to i64',
                               f'  {reg} = call ptr {self.usar("reservar")}(i64 {n})']
            self.no_heap.append(reg)
        else:
            self.alocacoes.append(f'  {reg} = alloca {ty(t)}')
        return reg

    # ============================================================== programa
    def gerar(self, arvore):
        """Devolve o módulo LLVM IR completo, como texto."""
        itens = arvore.item()
        for item in itens:                     # nomes no IR de fichas, receitas e globais
            if item.declFicha() and hasattr(item.declFicha(), 'ficha'):
                f = item.declFicha().ficha
                f.nome_ir = f'%ficha.{ascii_nome(f.nome)}.{len(self.fichas)}'
                self.fichas.append(f)
            elif item.declReceita():
                s = item.declReceita().simbolo
                s.nome_ir = f'@r.{ascii_nome(s.nome)}.{self.numero()}'
            elif item.sentenca() and item.sentenca().declaracao():
                s = getattr(item.sentenca().declaracao(), 'simbolo', None)
                if s is not None and s.categoria == 'var':
                    s.nome_ir = f'@g.{ascii_nome(s.nome)}.{self.numero()}'
                    self.globais.append(s)
        funcoes = [self.receita(item.declReceita()) for item in itens if item.declReceita()]
        funcoes.insert(0, self.principal(itens))

        partes = ['; Programa Quipo traduzido para LLVM IR', '']
        for f in self.fichas:
            campos = ', '.join(ty(t) for t in f.campos.values())
            partes.append(f'{f.nome_ir} = type {{ {campos} }}')
        if self.fichas:
            partes.append('')
        for s in self.globais:
            partes.append(f'{s.nome_ir} = global {ty(s.tipo)} zeroinitializer')
        if self.globais:
            partes.append('')
        partes += funcoes
        partes += self.ambiente()
        return '\n'.join(partes) + '\n'

    def ambiente(self):
        """Constantes de texto, rotinas de apoio usadas e declarações da libc."""
        msgs, rotinas = AE.rotinas(self.usados, self.reducoes, self.cadeia)
        linhas = ['; ---------- ambiente de execução da Quipo ----------']
        linhas += [AE.constante_texto(f'@.msg.{chave}', texto) for chave, texto in msgs.items()]
        linhas += [AE.constante_texto(nome, texto) for texto, nome in self.cadeias.items()]
        return linhas + rotinas + AE.DECLARACOES

    def nova_funcao(self):
        self.alocacoes, self.corpo, self.terminado = [], [], False
        self.lacos = []              # rótulo de saída de cada laço aberto (para 'basta')
        self.no_heap = []

    def principal(self, itens):
        """@main: inicializa as globais e executa as sentenças do nível do arquivo."""
        self.nova_funcao()
        for s in self.globais:
            self.inicializar(s.nome_ir, s.tipo)
        for item in itens:
            if item.sentenca():
                self.sentenca(item.sentenca())
        self.terminar('ret i32 0')
        return '\n'.join(['define i32 @main() {', 'entrada:'] + self.alocacoes + self.corpo
                         + ['}', ''])

    # ========================================================= ITEM V: receitas
    def receita(self, ctx):
        """receita f usa ... dá T exige C << ... >>  ->  define T @r.f.N(...)"""
        s = ctx.simbolo
        self.nova_funcao()
        params = []
        for k, p in enumerate(ctx.params_simbolos):
            arg = f'%a.{k}.{ascii_nome(p.nome)}'
            if p.por_referencia:
                params.append(f'ptr {arg}')
                p.nome_ir = arg
            else:
                params.append(f'{ty(p.tipo)} {arg}')
                p.nome_ir = self.alocar(p.tipo, p.nome)
                self.emitir(f'store {ty(p.tipo)} {arg}, ptr {p.nome_ir}')
        if s.tem_exige:                        # pré-condição, testada na entrada
            params.append('i32 %linha.chamada')
            c = self.valor(ctx.expr())
            ok, falha = self.novo('exige.ok'), self.novo('exige.falha')
            self.terminar(f'br i1 {c}, label %{ok}, label %{falha}')
            self.rotulo(falha)
            self.emitir(f'call void {self.usar("erro_exige")}(i32 %linha.chamada, '
                        f'ptr {self.cadeia(s.nome)})')
            self.terminar('unreachable')
            self.rotulo(ok)
        self.bloco(ctx.bloco())
        ret = s.tipo.retorno
        if ret is VAZIO:
            self.terminar('ret void')
        else:
            self.terminar(f'ret {ty(ret)} {self.valor_inicial(ret)}')
        cab = f'define {ty(ret)} {s.nome_ir}({", ".join(params)}) {{'
        return '\n'.join([cab, 'entrada:'] + self.alocacoes + self.corpo + ['}', ''])

    # ================================================== ITEM I: valores iniciais
    def valor_inicial(self, t):
        if isinstance(t, T.Faixa):
            return str(t.lo) if t.base is INTEIRO else real_ir(t.lo)
        b = T.base(t)
        if b is INTEIRO: return '0'
        if b is REAL: return real_ir(0.0)
        if b is LOGICO: return 'false'
        if b is TEXTO: return self.cadeia('')
        raise ValueError(t)

    def inicializar(self, ptr, t):
        """Guarda em ptr o valor inicial do tipo (também em cada elemento e campo)."""
        if t.escalar:
            self.emitir(f'store {ty(t)} {self.valor_inicial(t)}, ptr {ptr}')
        elif T.zero_inicial(t):
            p, n = self.temp(), self.temp()
            self.emitir(f'{p} = getelementptr {ty(t)}, ptr null, i32 1')
            self.emitir(f'{n} = ptrtoint ptr {p} to i64')
            self.emitir(f'call void @llvm.memset.p0.i64(ptr {ptr}, i8 0, i64 {n}, i1 false)')
        elif isinstance(t, T.Ficha):
            for k, ct in enumerate(t.campos.values()):
                q = self.temp()
                self.emitir(f'{q} = getelementptr {ty(t)}, ptr {ptr}, i32 0, i32 {k}')
                self.inicializar(q, ct)
        else:                                  # fileira cujo valor inicial não é zero
            i = self.alocar(INTEIRO, 'i_ini')
            self.emitir(f'store i32 0, ptr {i}')
            cond, corpo, fim = self.novo('ini.cond'), self.novo('ini.corpo'), self.novo('ini.fim')
            self.rotulo(cond)
            v, c = self.temp(), self.temp()
            self.emitir(f'{v} = load i32, ptr {i}')
            self.emitir(f'{c} = icmp slt i32 {v}, {t.tamanho}')
            self.terminar(f'br i1 {c}, label %{corpo}, label %{fim}')
            self.rotulo(corpo)
            q = self.temp()
            self.emitir(f'{q} = getelementptr {ty(t)}, ptr {ptr}, i32 0, i32 {v}')
            self.inicializar(q, t.elemento)
            w = self.temp()
            self.emitir(f'{w} = add i32 {v}, 1')
            self.emitir(f'store i32 {w}, ptr {i}')
            self.terminar(f'br label %{cond}')
            self.rotulo(fim)

    # ======================================================= ITEM IV: sentenças
    def bloco(self, ctx):
        for s in ctx.sentenca():
            self.sentenca(s)

    def sentenca(self, ctx):
        """Despacha para s_<Regra> conforme o tipo da sentença."""
        filho = ctx.getChild(0)
        getattr(self, 's_' + type(filho).__name__[:-len('Context')])(filho)

    def s_Declaracao(self, ctx):
        s = getattr(ctx, 'simbolo', None)
        if s is None or s.categoria == 'const':     # constante: o valor vai direto no uso
            return
        if not s.global_:
            s.nome_ir = self.alocar(s.tipo, s.nome)
            if not ctx.VALE():
                self.inicializar(s.nome_ir, s.tipo)
        if ctx.VALE():
            v = self.convertido(ctx.expr(), s.tipo, ctx.start.line)
            self.emitir(f'store {ty(s.tipo)} {v}, ptr {s.nome_ir}')

    def s_Atribuicao(self, ctx):
        """alvo recebe expr: calcula o valor, depois o endereço, e faz store."""
        alvo = ctx.alvo()
        t = alvo.tipo
        v = self.convertido(ctx.expr(), t, ctx.start.line)
        ptr, _ = self.endereco(alvo.simbolo, alvo.seletor(), alvo.ID().getText())
        self.emitir(f'store {ty(t)} {v}, ptr {ptr}')

    def s_Chamada(self, ctx):
        self.chamada(ctx)

    def s_Condicional(self, ctx):
        """quando C << A >> contrario << B >>  ->  br C, entao, senao ... fim_quando"""
        fim = self.novo('fim_quando')
        self._condicional(ctx, fim)
        self.rotulo(fim)

    def _condicional(self, ctx, fim):
        c = self.valor(ctx.expr())
        entao, senao = self.novo('entao'), self.novo('senao')
        blocos = ctx.bloco()
        tem_senao = ctx.condicional() is not None or len(blocos) == 2
        self.terminar(f'br i1 {c}, label %{entao}, label %{senao if tem_senao else fim}')
        self.rotulo(entao)
        self.bloco(blocos[0])
        self.terminar(f'br label %{fim}')
        if tem_senao:
            self.rotulo(senao)
            if ctx.condicional() is not None:  # contrario quando ...
                self._condicional(ctx.condicional(), fim)
            else:
                self.bloco(blocos[1])
                self.terminar(f'br label %{fim}')

    def s_Durante(self, ctx):
        """durante C << A >>  ->  cond: br C, corpo, fim / corpo: A; br cond"""
        cond, corpo, fim = self.novo('durante.cond'), self.novo('durante.corpo'), self.novo('durante.fim')
        self.rotulo(cond)
        c = self.valor(ctx.expr())
        self.terminar(f'br i1 {c}, label %{corpo}, label %{fim}')
        self.rotulo(corpo)
        self.lacos.append(fim)
        self.bloco(ctx.bloco())
        self.lacos.pop()
        self.terminar(f'br label %{cond}')
        self.rotulo(fim)

    def s_Conte(self, ctx):
        """conte i em A até B pulando P << corpo >> (A e B avaliados uma vez só)."""
        ini = self.convertido(ctx.expr(0), INTEIRO, ctx.start.line)
        lim = self.convertido(ctx.expr(1), INTEIRO, ctx.start.line)
        passo = int(ctx.INT_LIT().getText()) * (-1 if ctx.MENOS() else 1) if ctx.PULANDO() else 1
        compara = 'sle' if passo > 0 else 'sge'
        s = ctx.simbolo
        s.nome_ir = self.alocar(INTEIRO, s.nome)
        fim_reg = self.alocar(INTEIRO, s.nome + '_fim')
        self.emitir(f'store i32 {ini}, ptr {s.nome_ir}')
        self.emitir(f'store i32 {lim}, ptr {fim_reg}')
        cond, corpo, prox, fim = (self.novo('conte.cond'), self.novo('conte.corpo'),
                                  self.novo('conte.prox'), self.novo('conte.fim'))
        self.rotulo(cond)
        v, f, c = self.temp(), self.temp(), self.temp()
        self.emitir(f'{v} = load i32, ptr {s.nome_ir}')
        self.emitir(f'{f} = load i32, ptr {fim_reg}')
        self.emitir(f'{c} = icmp {compara} i32 {v}, {f}')
        self.terminar(f'br i1 {c}, label %{corpo}, label %{fim}')
        self.rotulo(corpo)
        self.lacos.append(fim)
        self.bloco(ctx.bloco())
        self.lacos.pop()
        self.rotulo(prox)
        # a próxima volta é decidida em 64 bits: somar o passo nunca dá a volta no inteiro
        v2, w, nx, f2, f64, ok, nv = (self.temp() for _ in range(7))
        self.emitir(f'{v2} = load i32, ptr {s.nome_ir}')
        self.emitir(f'{w} = sext i32 {v2} to i64')
        self.emitir(f'{nx} = add i64 {w}, {passo}')
        self.emitir(f'{f2} = load i32, ptr {fim_reg}')
        self.emitir(f'{f64} = sext i32 {f2} to i64')
        self.emitir(f'{ok} = icmp {compara} i64 {nx}, {f64}')
        self.emitir(f'{nv} = trunc i64 {nx} to i32')
        self.emitir(f'store i32 {nv}, ptr {s.nome_ir}')
        self.terminar(f'br i1 {ok}, label %{corpo}, label %{fim}')
        self.rotulo(fim)

    def s_Interrupcao(self, ctx):
        """basta: salta para o fim do laço mais interno."""
        self.terminar(f'br label %{self.lacos[-1]}')

    def s_Retorno(self, ctx):
        r = ctx.receita
        if r.tipo.retorno is VAZIO:
            self.terminar('ret void')
            return
        v = self.convertido(ctx.expr(), r.tipo.retorno, ctx.start.line)
        self.terminar(f'ret {ty(r.tipo.retorno)} {v}')

    # ===================================== conversão inteiro->real e faixas
    def converter(self, v, de, para):
        if T.base(para) is REAL and T.base(de) is INTEIRO:
            if v.lstrip('-').isdigit():        # constante: converte já
                return real_ir(int(v))
            r = self.temp()
            self.emitir(f'{r} = sitofp i32 {v} to double')
            return r
        return v

    def convertido(self, expr_ctx, destino, linha):
        """Valor da expressão já convertido para o destino e verificado contra a faixa."""
        v = self.valor(expr_ctx)
        v = self.converter(v, expr_ctx.tipo, destino)
        if isinstance(destino, T.Faixa) and expr_ctx.const is None:
            self.verificar_faixa(v, destino, linha)
        return v

    def verificar_faixa(self, v, t, linha):
        if t.base is INTEIRO:
            self.emitir(f'call void {self.usar("faixa_i32")}(i32 {v}, i32 {t.lo}, i32 {t.hi}, '
                        f'i32 {linha}, ptr {self.cadeia(t.nome)})')
        else:
            self.emitir(f'call void {self.usar("faixa_f64")}(double {v}, double {real_ir(t.lo)}, '
                        f'double {real_ir(t.hi)}, i32 {linha}, ptr {self.cadeia(t.nome)})')

    # ============================================ endereços: v@i e r:campo
    def endereco(self, simb, seletores, nome):
        """Endereço de nome@i:campo...; devolve (ptr, tipo). Índice variável é
        verificado em tempo de execução por @__qp_indice."""
        ptr, t = simb.nome_ir, simb.tipo
        caminho = nome
        for sel in seletores:
            tb = sel.tipo_base
            q = self.temp()
            if sel.ARROBA():
                idx = sel.indice()
                if idx.const is not None:
                    off = str(idx.const - tb.lo)
                else:
                    if idx.ID():
                        iv = self.carregar_simbolo(idx.simbolo)
                    else:
                        iv = self.valor(idx.expr())
                    off = self.temp()
                    self.emitir(f'{off} = call i32 {self.usar("indice")}(i32 {iv}, i32 {tb.lo}, '
                                f'i32 {tb.hi}, i32 {sel.start.line}, ptr {self.cadeia(caminho)})')
                self.emitir(f'{q} = getelementptr {ty(tb)}, ptr {ptr}, i32 0, i32 {off}')
                t = tb.elemento
            else:
                self.emitir(f'{q} = getelementptr {ty(tb)}, ptr {ptr}, i32 0, i32 {sel.indice_campo}')
                t = list(tb.campos.values())[sel.indice_campo]
            ptr = q
            caminho += sel.getText()
        return ptr, t

    def endereco_lvalue(self, expr_ctx):
        """Endereço do argumento passado por referência (fileira ou ficha)."""
        lv = self.lvalue(expr_ctx)
        return self.endereco(lv.primaria().simbolo, lv.seletor(), lv.primaria().ID().getText())

    @staticmethod
    def lvalue(ctx):
        c = ctx
        while not isinstance(c, P.PosfixaContext):
            c = c.getChild(0)
        return c

    def carregar_simbolo(self, s):
        if s.categoria == 'const':
            return self.literal(s.valor, s.tipo)
        r = self.temp()
        self.emitir(f'{r} = load {ty(s.tipo)}, ptr {s.nome_ir}')
        return r

    def literal(self, v, t):
        b = T.base(t)
        if b is INTEIRO: return str(int(v))
        if b is REAL: return real_ir(v)
        if b is LOGICO: return 'true' if v else 'false'
        return self.cadeia(v)

    # ============================================== chamadas (itens III e V)
    def chamada(self, ctx):
        """f[args] -> call. Devolve o registrador do resultado (None se não há)."""
        args = ctx.argumento()
        if ctx.nativa:
            return self.nativa(ctx, ctx.nativa, args)
        s = ctx.simbolo
        partes = []
        for (pn, pt), a in zip(s.tipo.parametros, args):
            if isinstance(pt, (T.Fileira, T.Ficha)):
                ptr, _ = self.endereco_lvalue(a.expr())
                partes.append(f'ptr {ptr}')
            else:
                v = self.convertido(a.expr(), pt, ctx.start.line)
                partes.append(f'{ty(pt)} {v}')
        if s.tem_exige:
            partes.append(f'i32 {ctx.start.line}')
        ret = s.tipo.retorno
        if ret is VAZIO:
            self.emitir(f'call void {s.nome_ir}({", ".join(partes)})')
            return None
        r = self.temp()
        self.emitir(f'{r} = call {ty(ret)} {s.nome_ir}({", ".join(partes)})')
        return r

    def nativa(self, ctx, nome, args):
        """Funções nativas (item III da especificação)."""
        linha = ctx.start.line
        if nome in ('mostre', 'exiba'):
            valores = []
            for a in args:                     # 1º: avalia, da esquerda para a direita
                t = T.base(a.expr().tipo)
                v = self.valor(a.expr())
                if t in (INTEIRO, REAL) and (t is REAL or a.casas is not None):
                    v = self.converter(v, t, REAL)
                valores.append((a, t, v))
            for a, t, v in valores:            # 2º: escreve
                if t is INTEIRO and a.casas is None:
                    self.emitir(f'call void {self.usar("escreve_i32")}(i32 {v})')
                elif t in (INTEIRO, REAL):
                    casas = 2 if a.casas is None else a.casas
                    self.emitir(f'call void {self.usar("escreve_f64")}(double {v}, i32 {casas})')
                elif t is TEXTO:
                    self.emitir(f'call void {self.usar("escreve_txt")}(ptr {v})')
                else:
                    self.emitir(f'call void {self.usar("escreve_log")}(i1 {v})')
            if nome == 'mostre':
                self.emitir(f'call void {self.usar("nova_linha")}()')
            return None
        r = self.temp()
        if nome == 'pegue_inteiro':
            self.emitir(f'{r} = call i32 {self.usar("pegue_i32")}(i32 {linha})')
        elif nome == 'pegue_real':
            self.emitir(f'{r} = call double {self.usar("pegue_f64")}(i32 {linha})')
        elif nome == 'pegue_texto':
            self.emitir(f'{r} = call ptr {self.usar("pegue_txt")}()')
        elif nome == 'acabou':
            self.emitir(f'{r} = call i1 {self.usar("acabou")}()')
        elif nome in ('soma_de', 'produto_de', 'maior_de', 'menor_de', 'media_de'):
            ptr, ft = self.endereco_lvalue(args[0].expr())
            el = ty(ft.elemento)
            self.reducoes.add((nome, el))
            rt = 'double' if nome == 'media_de' else el
            self.emitir(f'{r} = call {rt} @__qp_{nome}_{el}(ptr {ptr}, i32 {ft.tamanho})')
        elif nome == 'comprimento':
            v = self.valor(args[0].expr())
            n = self.temp()
            self.emitir(f'{n} = call i64 @strlen(ptr {v})')
            self.emitir(f'{r} = trunc i64 {n} to i32')
        elif nome == 'raiz':
            v = self.converter(self.valor(args[0].expr()), args[0].expr().tipo, REAL)
            self.emitir(f'{r} = call double {self.usar("raiz")}(double {v}, i32 {linha})')
        elif nome == 'absoluto':
            t = T.base(args[0].expr().tipo)
            v = self.valor(args[0].expr())
            if t is INTEIRO:
                self.emitir(f'{r} = call i32 @llvm.abs.i32(i32 {v}, i1 false)')
            else:
                self.emitir(f'{r} = call double @llvm.fabs.f64(double {v})')
        elif nome == 'inteiro_de':
            t = args[0].expr().tipo
            v = self.valor(args[0].expr())
            if T.base(t) is INTEIRO:
                return v
            self.emitir(f'{r} = fptosi double {v} to i32')
        else:                                  # tamanho e índices: já calculados
            return str(ctx.valor_nativo)
        return r

    # ===================================================== ITEM II: expressões
    # Cada x_<Regra> gera o código de um nível da gramática e devolve o
    # registrador (ou a constante) com o resultado.
    def valor(self, ctx):
        c = getattr(ctx, 'const', None)
        if c is not None and T.base(ctx.tipo) in (INTEIRO, REAL, LOGICO):
            return self.literal(c, ctx.tipo)       # expressão constante: valor pronto
        return getattr(self, 'x_' + type(ctx).__name__[:-len('Context')])(ctx)

    def x_Expr(self, ctx):
        return self.valor(ctx.ou())

    def x_Ou(self, ctx):
        return self._logica(ctx.e(), True)

    def x_E(self, ctx):
        return self._logica(ctx.nao(), False)

    def _logica(self, filhos, curto_em):
        """.e. / .ou. com curto-circuito (resultado guardado numa alloca)."""
        if len(filhos) == 1:
            return self.valor(filhos[0])
        res = self.alocar(LOGICO, 'logico')
        fim = self.novo('logico.fim')
        for k, f in enumerate(filhos):
            v = self.valor(f)
            self.emitir(f'store i1 {v}, ptr {res}')
            if k < len(filhos) - 1:
                prox = self.novo('logico.prox')
                if curto_em:
                    self.terminar(f'br i1 {v}, label %{fim}, label %{prox}')
                else:
                    self.terminar(f'br i1 {v}, label %{prox}, label %{fim}')
                self.rotulo(prox)
        self.rotulo(fim)
        r = self.temp()
        self.emitir(f'{r} = load i1, ptr {res}')
        return r

    def x_Nao(self, ctx):
        if ctx.NAO() is None:
            return self.valor(ctx.igualdade())
        v = self.valor(ctx.nao())
        r = self.temp()
        self.emitir(f'{r} = xor i1 {v}, true')
        return r

    def x_Igualdade(self, ctx):
        rs = ctx.relacional()
        if len(rs) == 1:
            return self.valor(rs[0])
        return self._comparar(ctx.getChild(1).getText(), rs[0], rs[1])

    def x_Relacional(self, ctx):
        ads = ctx.aditiva()
        if len(ads) == 1:
            return self.valor(ads[0])
        return self._comparar(ctx.getChild(1).getText(), ads[0], ads[1])

    def _comparar(self, op, a_ctx, b_ctx):
        """= ~= < <= > >=: icmp (inteiro, lógico, texto via strcmp) ou fcmp (real)."""
        ta, tb = T.base(a_ctx.tipo), T.base(b_ctx.tipo)
        a, b = self.valor(a_ctx), self.valor(b_ctx)
        r = self.temp()
        inteiro = {'=': 'eq', '~=': 'ne', '<': 'slt', '<=': 'sle', '>': 'sgt', '>=': 'sge'}
        if ta is TEXTO:
            k = self.temp()
            self.emitir(f'{k} = call i32 @strcmp(ptr {a}, ptr {b})')
            self.emitir(f'{r} = icmp {inteiro[op]} i32 {k}, 0')
        elif REAL in (ta, tb):
            a, b = self.converter(a, ta, REAL), self.converter(b, tb, REAL)
            pred = {'=': 'oeq', '~=': 'une', '<': 'olt', '<=': 'ole', '>': 'ogt', '>=': 'oge'}[op]
            self.emitir(f'{r} = fcmp {pred} double {a}, {b}')
        else:
            self.emitir(f'{r} = icmp {inteiro[op]} {ty(ta)} {a}, {b}')
        return r

    def x_Aditiva(self, ctx):
        return self._aritmetica(ctx, ctx.mult())

    def x_Mult(self, ctx):
        return self._aritmetica(ctx, ctx.unaria())

    def _aritmetica(self, ctx, filhos):
        """+ - * / quociente resto, da esquerda para a direita. Divisor que não é
        constante diferente de zero é verificado em tempo de execução."""
        v = self.valor(filhos[0])
        t = T.base(filhos[0].tipo)
        for k in range(1, len(filhos)):
            op = ctx.getChild(2 * k - 1).getSymbol()
            f = filhos[k]
            u, tu = self.valor(f), T.base(f.tipo)
            o = op.text
            r = self.temp()
            if o in ('quociente', 'resto'):
                if f.const is None or f.const == 0:
                    self.emitir(f'call void {self.usar("divisor_i32")}(i32 {u}, i32 {op.line})')
                self._divisao_inteira(r, o, v, u, f.const)
                t = INTEIRO
            elif o == '/' or REAL in (t, tu):
                a, b = self.converter(v, t, REAL), self.converter(u, tu, REAL)
                if o == '/' and (f.const is None or f.const == 0):
                    self.emitir(f'call void {self.usar("divisor_f64")}(double {b}, i32 {op.line})')
                instr = {'+': 'fadd', '-': 'fsub', '*': 'fmul', '/': 'fdiv'}[o]
                self.emitir(f'{r} = {instr} double {a}, {b}')
                t = REAL
            else:
                instr = {'+': 'add', '-': 'sub', '*': 'mul'}[o]
                self.emitir(f'{r} = {instr} i32 {v}, {u}')
                t = INTEIRO
            v = r
        return v

    def _divisao_inteira(self, r, o, v, u, const):
        """quociente/resto em i32. No LLVM, sdiv/srem de -2147483648 por -1 é
        indefinido (no x86_64 derruba o programa): com divisor -1 o quociente é
        0 - v (o estouro dá a volta) e o resto é 0, como na dobra da fase 3."""
        instr = 'sdiv' if o == 'quociente' else 'srem'
        if const == -1:
            self.emitir(f'{r} = sub i32 0, {v}' if o == 'quociente' else f'{r} = add i32 0, 0')
            return
        if const is not None:                    # constante diferente de 0 e de -1
            self.emitir(f'{r} = {instr} i32 {v}, {u}')
            return
        menos1, d, q = self.temp(), self.temp(), self.temp()
        self.emitir(f'{menos1} = icmp eq i32 {u}, -1')
        self.emitir(f'{d} = select i1 {menos1}, i32 1, i32 {u}')
        self.emitir(f'{q} = {instr} i32 {v}, {d}')
        if o == 'quociente':
            n = self.temp()
            self.emitir(f'{n} = sub i32 0, {v}')
            self.emitir(f'{r} = select i1 {menos1}, i32 {n}, i32 {q}')
        else:
            self.emitir(f'{r} = select i1 {menos1}, i32 0, i32 {q}')

    def x_Unaria(self, ctx):
        if ctx.MENOS() is None:
            return self.valor(ctx.potencia())
        v = self.valor(ctx.unaria())
        r = self.temp()
        if T.base(ctx.unaria().tipo) is REAL:
            self.emitir(f'{r} = fneg double {v}')
        else:
            self.emitir(f'{r} = sub i32 0, {v}')
        return r

    def x_Potencia(self, ctx):
        """a ^ b: inteiro com @__qp_pot_i32; real com @llvm.pow.f64."""
        if ctx.POT() is None:
            return self.valor(ctx.posfixa())
        tb, te = T.base(ctx.posfixa().tipo), T.base(ctx.unaria().tipo)
        b, e = self.valor(ctx.posfixa()), self.valor(ctx.unaria())
        r = self.temp()
        if tb is INTEIRO and te is INTEIRO:
            self.emitir(f'{r} = call i32 {self.usar("pot_i32")}(i32 {b}, i32 {e}, '
                        f'i32 {ctx.POT().getSymbol().line})')
        else:
            b, e = self.converter(b, tb, REAL), self.converter(e, te, REAL)
            self.emitir(f'{r} = call double @llvm.pow.f64(double {b}, double {e})')
        return r

    def x_Posfixa(self, ctx):
        prim = ctx.primaria()
        if not ctx.seletor():
            return self.valor(prim)
        ptr, t = self.endereco(prim.simbolo, ctx.seletor(), prim.ID().getText())
        r = self.temp()
        self.emitir(f'{r} = load {ty(t)}, ptr {ptr}')
        return r

    def x_Primaria(self, ctx):
        if ctx.TEXTO_LIT():
            return self.cadeia(decodificar_texto(ctx.TEXTO_LIT().getText()))
        if ctx.chamada():
            return self.chamada(ctx.chamada())
        if ctx.ID():
            return self.carregar_simbolo(ctx.simbolo)
        if ctx.expr():
            return self.valor(ctx.expr())
        return self.literal(ctx.const, ctx.tipo)
