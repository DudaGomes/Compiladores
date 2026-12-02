"""Ambiente de execução da Quipo: rotinas de apoio escritas em LLVM IR.

O gerador (fase 4) só chama estas rotinas; aqui elas são definidas, e só
entram no programa as que ele usa. Todas se chamam @__qp_<nome>:

    saída ............ escreve_i32, escreve_f64, escreve_txt, escreve_log, nova_linha
    entrada .......... pegue_i32, pegue_f64, pegue_txt, acabou
                       (apoio: fim_numero, entrada_invalida, real_valido)
    verificações ..... indice (fileira), faixa_i32 / faixa_f64 (tipo com faixa),
                       divisor_i32 / divisor_f64, pot_i32, raiz, erro_exige
    memória .......... reservar (malloc das fileiras locais grandes)
    reduções ......... soma_de, produto_de, maior_de, menor_de, media_de (_i32 ou _double)

Erros de execução escrevem "Erro de execução na linha N: ..." e terminam com código 1.
"""
import sys

STDIN = '@__stdinp' if sys.platform == 'darwin' else '@stdin'
ERRO_EXEC = 'Erro de execução na linha %d: '
NL, ASPA = chr(10), chr(39)

# Funções da biblioteca C e intrínsecas do LLVM usadas pelo código gerado.
DECLARACOES = [
    'declare i32 @printf(ptr, ...)', 'declare i32 @scanf(ptr, ...)',
    'declare i32 @getchar()', 'declare i32 @ungetc(i32, ptr)',
    'declare void @exit(i32)', 'declare ptr @malloc(i64)',
    'declare i32 @strcmp(ptr, ptr)', 'declare i64 @strlen(ptr)',
    'declare double @strtod(ptr, ptr)', 'declare void @free(ptr)',
    'declare double @llvm.pow.f64(double, double)',
    'declare double @llvm.sqrt.f64(double)', 'declare double @llvm.fabs.f64(double)',
    'declare i32 @llvm.abs.i32(i32, i1)',
    'declare void @llvm.memset.p0.i64(ptr, i8, i64, i1)',
]


def constante_texto(nome, texto):
    """Constante global com o texto em UTF-8 terminado em zero (string C)."""
    b = texto.encode('utf-8') + b'\0'
    esc = ''.join(chr(c) if 32 <= c < 127 and c not in (34, 92) else '\\%02X' % c for c in b)
    return f'{nome} = private unnamed_addr constant [{len(b)} x i8] c"{esc}"'


def rotinas(usados, reducoes, cadeia):
    """Devolve (mensagens, linhas): os textos @.msg.* usados e o código das rotinas.
    'usados' tem os nomes pedidos pelo gerador; 'cadeia' registra um texto do programa."""
    u = usados
    msgs = {}

    def msg(chave, texto):
        msgs[chave] = texto
        return f'@.msg.{chave}'

    def falha(texto, *args):
        """Escreve o erro de execução e termina o programa com código 1."""
        params = ''.join(f', {a}' for a in args)
        return [f'  call i32 (ptr, ...) @printf(ptr {texto}{params})',
                '  call void @exit(i32 1)', '  unreachable']

    corpo = []
    # ------------------------------------------------------------- saída
    if 'escreve_i32' in u:
        corpo += ['define private void @__qp_escreve_i32(i32 %v) {',
                  f'  call i32 (ptr, ...) @printf(ptr {msg("d", "%d")}, i32 %v)',
                  '  ret void', '}']
    if 'escreve_f64' in u:
        corpo += ['define private void @__qp_escreve_f64(double %v, i32 %casas) {',
                  f'  call i32 (ptr, ...) @printf(ptr {msg("f", "%.*f")}, i32 %casas, double %v)',
                  '  ret void', '}']
    if 'escreve_txt' in u:
        corpo += ['define private void @__qp_escreve_txt(ptr %v) {',
                  f'  call i32 (ptr, ...) @printf(ptr {msg("s", "%s")}, ptr %v)',
                  '  ret void', '}']
    if 'escreve_log' in u:
        corpo += ['define private void @__qp_escreve_log(i1 %v) {',
                  f'  %p = select i1 %v, ptr {msg("verdade", "verdade")}, '
                  f'ptr {msg("mentira", "mentira")}',
                  f'  call i32 (ptr, ...) @printf(ptr {msg("s", "%s")}, ptr %p)',
                  '  ret void', '}']
    if 'nova_linha' in u:
        corpo += ['define private void @__qp_nova_linha() {',
                  f'  call i32 (ptr, ...) @printf(ptr {msg("nl", NL)})',
                  '  ret void', '}']

    # ----------------------------------------------------------- entrada
    if 'pegue_i32' in u or 'pegue_f64' in u:
        u.add('fim_numero')
        corpo += [f'@{STDIN[1:]} = external global ptr',
                  '; depois de um número só pode vir espaço, quebra de linha ou o fim da entrada',
                  'define private i1 @__qp_fim_numero() {',
                  '  %c = call i32 @getchar()',
                  '  %eof = icmp eq i32 %c, -1', '  br i1 %eof, label %sim, label %testa',
                  'testa:',
                  '  %e1 = icmp eq i32 %c, 32', '  %e2 = icmp eq i32 %c, 10',
                  '  %e3 = icmp eq i32 %c, 9', '  %e4 = icmp eq i32 %c, 13',
                  '  %o1 = or i1 %e1, %e2', '  %o2 = or i1 %e3, %e4', '  %esp = or i1 %o1, %o2',
                  f'  %f = load ptr, ptr {STDIN}', '  call i32 @ungetc(i32 %c, ptr %f)',
                  '  ret i1 %esp',
                  'sim:', '  ret i1 true', '}',
                  'define private void @__qp_entrada_invalida(i32 %linha) {',
                  *falha(msg("entrada", ERRO_EXEC + "entrada inválida" + NL), 'i32 %linha'),
                  '}']
    if 'pegue_i32' in u:
        corpo += ['define private i32 @__qp_pegue_i32(i32 %linha) {',
                  '  %x = alloca i64', '  store i64 0, ptr %x',
                  f'  %r = call i32 (ptr, ...) @scanf(ptr {msg("ld", "%lld")}, ptr %x)',
                  '  %fim = icmp eq i32 %r, -1', '  br i1 %fim, label %vazio, label %testa',
                  'vazio:', '  ret i32 0',
                  'testa:', '  %ok = icmp eq i32 %r, 1', '  br i1 %ok, label %faixa, label %ruim',
                  'faixa:', '  %v = load i64, ptr %x',
                  '  %a = icmp sge i64 %v, -2147483648', '  %b = icmp sle i64 %v, 2147483647',
                  '  %cabe = and i1 %a, %b', '  br i1 %cabe, label %final, label %ruim',
                  'final:', '  %t = call i1 @__qp_fim_numero()', '  br i1 %t, label %bom, label %ruim',
                  'ruim:', '  call void @__qp_entrada_invalida(i32 %linha)', '  unreachable',
                  'bom:', '  %w = trunc i64 %v to i32', '  ret i32 %w', '}']
    if 'pegue_f64' in u:
        corpo += ['; número real: sinal opcional, dígitos e, se houver ponto, dígitos dos dois lados',
                  'define private i1 @__qp_real_valido(ptr %s) {',
                  'entrada:', '  %c0 = load i8, ptr %s',
                  '  %sinal = icmp eq i8 %c0, 45', '  %mais = icmp eq i8 %c0, 43',
                  '  %tem_sinal = or i1 %sinal, %mais',
                  '  %ini = select i1 %tem_sinal, i64 1, i64 0',
                  '  br label %laco',
                  'laco:',
                  '  %i = phi i64 [%ini, %entrada], [%i2, %prox]',
                  '  %pontos = phi i32 [0, %entrada], [%pontos2, %prox]',
                  '  %ant_dig = phi i1 [false, %entrada], [%eh_dig, %prox]',
                  '  %q = getelementptr i8, ptr %s, i64 %i', '  %c = load i8, ptr %q',
                  '  %fim = icmp eq i8 %c, 0', '  br i1 %fim, label %final, label %testa',
                  'testa:',
                  '  %ge0 = icmp uge i8 %c, 48', '  %le9 = icmp ule i8 %c, 57',
                  '  %eh_dig = and i1 %ge0, %le9',
                  '  %eh_ponto = icmp eq i8 %c, 46',
                  '  %ok_c = or i1 %eh_dig, %eh_ponto', '  br i1 %ok_c, label %ponto, label %nao',
                  'ponto:',
                  '  %primeiro = icmp eq i64 %i, %ini',
                  '  %ponto_sem_dig = and i1 %eh_ponto, %primeiro',
                  '  %pt_ant = and i1 %eh_ponto, %ant_dig', '  %pt_mal = xor i1 %pt_ant, %eh_ponto',
                  '  %ruim_pt = or i1 %pt_mal, %ponto_sem_dig',
                  '  br i1 %ruim_pt, label %nao, label %prox',
                  'prox:',
                  '  %inc = zext i1 %eh_ponto to i32', '  %pontos2 = add i32 %pontos, %inc',
                  '  %i2 = add i64 %i, 1', '  br label %laco',
                  'final:',
                  '  %um_ponto = icmp ule i32 %pontos, 1', '  %ok = and i1 %um_ponto, %ant_dig',
                  '  ret i1 %ok',
                  'nao:', '  ret i1 false', '}',
                  'define private double @__qp_pegue_f64(i32 %linha) {',
                  '  %b = alloca [512 x i8]', '  store i8 0, ptr %b',
                  f'  %r = call i32 (ptr, ...) @scanf(ptr {msg("lreal", " %511[-+0123456789.]")}, '
                  f'ptr %b)',
                  '  %eof = icmp eq i32 %r, -1', '  br i1 %eof, label %vazio, label %leu',
                  'vazio:', '  ret double 0.0',
                  'leu:', '  %um = icmp eq i32 %r, 1', '  br i1 %um, label %forma, label %ruim',
                  'forma:', '  %valido = call i1 @__qp_real_valido(ptr %b)',
                  '  br i1 %valido, label %final, label %ruim',
                  'final:', '  %t = call i1 @__qp_fim_numero()', '  br i1 %t, label %bom, label %ruim',
                  'ruim:', '  call void @__qp_entrada_invalida(i32 %linha)', '  unreachable',
                  'bom:', '  %v = call double @strtod(ptr %b, ptr null)', '  ret double %v', '}']
    if 'pegue_txt' in u:
        corpo += ['define private ptr @__qp_pegue_txt() {',
                  '  %b = call ptr @malloc(i64 256)', '  store i8 0, ptr %b',
                  f'  %r = call i32 (ptr, ...) @scanf(ptr {msg("ls", "%255s")}, ptr %b)',
                  '  %ok = icmp eq i32 %r, 1', '  br i1 %ok, label %bom, label %vazio',
                  'vazio:', f'  ret ptr {cadeia("")}',
                  'bom:',
                  f'  call i32 (ptr, ...) @scanf(ptr {msg("resto", "%*[^ " + chr(9) + NL + chr(13) + "]")})',
                  '  ret ptr %b', '}']
    if 'acabou' in u:
        if 'fim_numero' not in u:
            corpo += [f'@{STDIN[1:]} = external global ptr']
        corpo += ['define private i1 @__qp_acabou() {',
                  'entrada:', '  br label %le',
                  'le:', '  %c = call i32 @getchar()',
                  '  %eof = icmp eq i32 %c, -1', '  br i1 %eof, label %sim, label %testa',
                  'testa:',
                  '  %e1 = icmp eq i32 %c, 32', '  %e2 = icmp eq i32 %c, 10',
                  '  %e3 = icmp eq i32 %c, 9', '  %e4 = icmp eq i32 %c, 13',
                  '  %o1 = or i1 %e1, %e2', '  %o2 = or i1 %e3, %e4', '  %esp = or i1 %o1, %o2',
                  '  br i1 %esp, label %le, label %nao',
                  'nao:', f'  %f = load ptr, ptr {STDIN}',
                  '  call i32 @ungetc(i32 %c, ptr %f)', '  ret i1 false',
                  'sim:', '  ret i1 true', '}']

    # ------------------------------------------------ verificações de execução
    if 'indice' in u:
        corpo += ['define private i32 @__qp_indice(i32 %i, i32 %lo, i32 %hi, i32 %linha, ptr %nome) {',
                  '  %off = sub i32 %i, %lo', '  %n = sub i32 %hi, %lo', '  %n1 = add i32 %n, 1',
                  '  %ok = icmp ult i32 %off, %n1', '  br i1 %ok, label %bom, label %ruim',
                  'ruim:',
                  *falha(msg("indice", ERRO_EXEC + "índice %d fora da faixa %d até %d da fileira "
                             + ASPA + "%s" + ASPA + NL),
                         'i32 %linha', 'i32 %i', 'i32 %lo', 'i32 %hi', 'ptr %nome'),
                  'bom:', '  ret i32 %off', '}']
    if 'faixa_i32' in u:
        corpo += ['define private void @__qp_faixa_i32(i32 %v, i32 %lo, i32 %hi, i32 %linha, ptr %nome) {',
                  '  %a = icmp sge i32 %v, %lo', '  %b = icmp sle i32 %v, %hi', '  %ok = and i1 %a, %b',
                  '  br i1 %ok, label %bom, label %ruim',
                  'ruim:',
                  *falha(msg("faixai", ERRO_EXEC + "valor %d fora da faixa %d até %d do tipo "
                             + ASPA + "%s" + ASPA + NL),
                         'i32 %linha', 'i32 %v', 'i32 %lo', 'i32 %hi', 'ptr %nome'),
                  'bom:', '  ret void', '}']
    if 'faixa_f64' in u:
        corpo += ['define private void @__qp_faixa_f64(double %v, double %lo, double %hi, i32 %linha, '
                  'ptr %nome) {',
                  '  %a = fcmp oge double %v, %lo', '  %b = fcmp ole double %v, %hi', '  %ok = and i1 %a, %b',
                  '  br i1 %ok, label %bom, label %ruim',
                  'ruim:',
                  *falha(msg("faixaf", ERRO_EXEC + "valor %.2f fora da faixa %.2f até %.2f do tipo "
                             + ASPA + "%s" + ASPA + NL),
                         'i32 %linha', 'double %v', 'double %lo', 'double %hi', 'ptr %nome'),
                  'bom:', '  ret void', '}']
    if {'divisor_i32', 'divisor_f64'} & u:
        div0 = msg("div0", ERRO_EXEC + "divisão por zero" + NL)
    if 'divisor_i32' in u:
        corpo += ['define private void @__qp_divisor_i32(i32 %d, i32 %linha) {',
                  '  %z = icmp eq i32 %d, 0', '  br i1 %z, label %ruim, label %bom',
                  'ruim:', *falha(div0, 'i32 %linha'),
                  'bom:', '  ret void', '}']
    if 'divisor_f64' in u:
        corpo += ['define private void @__qp_divisor_f64(double %d, i32 %linha) {',
                  '  %z = fcmp oeq double %d, 0.0', '  br i1 %z, label %ruim, label %bom',
                  'ruim:', *falha(div0, 'i32 %linha'),
                  'bom:', '  ret void', '}']
    if 'pot_i32' in u:
        corpo += ['define private i32 @__qp_pot_i32(i32 %b, i32 %e, i32 %linha) {',
                  'entrada:', '  %neg = icmp slt i32 %e, 0', '  br i1 %neg, label %ruim, label %laco',
                  'ruim:',
                  *falha(msg("pot", ERRO_EXEC + "potência inteira com expoente negativo" + NL),
                         'i32 %linha'),
                  # exponenciação por quadrados: no máximo 31 voltas (o expoente é >= 0)
                  'laco:', '  %r = phi i32 [1, %entrada], [%r3, %corpo]',
                  '  %bb = phi i32 [%b, %entrada], [%b2, %corpo]',
                  '  %ee = phi i32 [%e, %entrada], [%e2, %corpo]',
                  '  %fim = icmp eq i32 %ee, 0', '  br i1 %fim, label %sai, label %corpo',
                  'corpo:', '  %bit = and i32 %ee, 1', '  %impar = icmp ne i32 %bit, 0',
                  '  %r2 = mul i32 %r, %bb', '  %r3 = select i1 %impar, i32 %r2, i32 %r',
                  '  %b2 = mul i32 %bb, %bb', '  %e2 = lshr i32 %ee, 1', '  br label %laco',
                  'sai:', '  ret i32 %r', '}']
    if 'raiz' in u:
        corpo += ['define private double @__qp_raiz(double %x, i32 %linha) {',
                  '  %neg = fcmp olt double %x, 0.0', '  br i1 %neg, label %ruim, label %bom',
                  'ruim:',
                  *falha(msg("raiz", ERRO_EXEC + "raiz de número negativo" + NL), 'i32 %linha'),
                  'bom:', '  %r = call double @llvm.sqrt.f64(double %x)', '  ret double %r', '}']
    if 'reservar' in u:
        corpo += ['define private ptr @__qp_reservar(i64 %n) {',
                  '  %p = call ptr @malloc(i64 %n)', '  %nulo = icmp eq ptr %p, null',
                  '  br i1 %nulo, label %ruim, label %bom',
                  'ruim:',
                  *falha(msg("memoria", "Erro de execução: memória insuficiente" + NL)),
                  'bom:', '  ret ptr %p', '}']
    if 'erro_exige' in u:
        corpo += ['define private void @__qp_erro_exige(i32 %linha, ptr %nome) {',
                  *falha(msg("exige", ERRO_EXEC + "exigência de " + ASPA + "%s" + ASPA
                             + " não atendida" + NL), 'i32 %linha', 'ptr %nome'),
                  '}']

    # ----------------------------------------------------------- reduções
    for nome, el in sorted(reducoes):
        corpo += reducao(nome, el)
    return msgs, corpo


def reducao(nome, el):
    """Rotina @__qp_<nome>_<el>(ptr v, i32 n) sobre uma fileira de i32 ou double."""
    if nome == 'media_de' and el == 'i32':        # média de inteiros: acumula em real
        return ['define private double @__qp_media_de_i32(ptr %v, i32 %n) {', 'entrada:',
                '  br label %laco', 'laco:',
                '  %acc = phi double [0.0, %entrada], [%acc2, %corpo]',
                '  %i = phi i32 [0, %entrada], [%i2, %corpo]',
                '  %fim = icmp sge i32 %i, %n', '  br i1 %fim, label %sai, label %corpo',
                'corpo:', '  %q = getelementptr i32, ptr %v, i32 %i', '  %x = load i32, ptr %q',
                '  %xd = sitofp i32 %x to double', '  %acc2 = fadd double %acc, %xd',
                '  %i2 = add i32 %i, 1', '  br label %laco',
                'sai:', '  %nd = sitofp i32 %n to double', '  %m = fdiv double %acc, %nd',
                '  ret double %m', '}']
    real = el == 'double'
    rt = 'double' if nome == 'media_de' else el
    if nome in ('soma_de', 'media_de'):           # acumulador começa no neutro da operação
        ini, op = ('0.0' if real else '0'), ('fadd' if real else 'add')
    elif nome == 'produto_de':
        ini, op = ('1.0' if real else '1'), ('fmul' if real else 'mul')
    else:                                         # maior_de / menor_de: começa no 1º elemento
        ini, op = '%p0', None
    L = [f'define private {rt} @__qp_{nome}_{el}(ptr %v, i32 %n) {{', 'entrada:',
         f'  %p0 = load {el}, ptr %v',
         '  br label %laco',
         'laco:',
         f'  %acc = phi {el} [{ini}, %entrada], [%acc2, %corpo]',
         f'  %i = phi i32 [{1 if op is None else 0}, %entrada], [%i2, %corpo]',
         '  %fim = icmp sge i32 %i, %n', '  br i1 %fim, label %sai, label %corpo',
         'corpo:',
         f'  %q = getelementptr {el}, ptr %v, i32 %i', f'  %x = load {el}, ptr %q']
    if op is not None:
        L.append(f'  %acc2 = {op} {el} %acc, %x')
    else:
        maior = nome == 'maior_de'
        if real:
            L.append(f'  %c = fcmp {"ogt" if maior else "olt"} double %x, %acc')
        else:
            L.append(f'  %c = icmp {"sgt" if maior else "slt"} i32 %x, %acc')
        L.append(f'  %acc2 = select i1 %c, {el} %x, {el} %acc')
    L += ['  %i2 = add i32 %i, 1', '  br label %laco', 'sai:']
    if nome == 'media_de':
        L += ['  %nd = sitofp i32 %n to double', '  %m = fdiv double %acc, %nd', '  ret double %m']
    else:
        L.append(f'  ret {el} %acc')
    L.append('}')
    return L
