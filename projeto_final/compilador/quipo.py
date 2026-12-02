#!/usr/bin/env python3
"""Compilador da Quipo.

Uso:
    ./quipo [-o nome] < programa.qpo

Lê o programa da entrada padrão e passa pelas fases:

    fonte ─► fase1_lexica ─► fase2_sintatica ─► fase3_semantica ─► fase4_gerador_llvm ─► clang
             (tokens)        (árvore)           (árvore anotada)    (LLVM IR)              (executável)

Saída padrão:
  - se houver erro: cada erro léxico, sintático ou semântico com a linha
    (código de saída 1; nada é gerado e o executável de uma compilação anterior
    com o mesmo nome é apagado);
  - se não houver erro: o código intermediário LLVM IR (gravado também em
    <nome>.ll), e o executável ./programa ou ./<nome> é gerado.
Código de saída: 0 sucesso, 1 erro no programa, 2 erro interno (falta o clang, etc.).
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)                                 # antlr4/ embutido
sys.path.insert(1, os.path.join(AQUI, "gerado"))          # analisadores gerados pelo ANTLR
sys.path.append(os.path.join(AQUI, "vendor"))            # llvmlite.ir embutido (se não houver o do pip)

import fase1_lexica  # noqa: E402
import fase2_sintatica  # noqa: E402
from fase3_semantica import Analisador  # noqa: E402
from fase4_gerador_llvm import Gerador  # noqa: E402

AMBIENTE = os.path.join(AQUI, "ambiente_execucao.c")

if hasattr(sys, "set_int_max_str_digits"):   # Python 3.11+: int() de um literal com milhares
    sys.set_int_max_str_digits(0)             # de dígitos (a fase 3 o recusa com mensagem)

# Sequências UTF-8 de mais de um byte: se aparecem, o arquivo é UTF-8 com algum byte ruim.
UTF8_MULTIBYTE = re.compile(rb"[\xc2-\xdf][\x80-\xbf]|[\xe0-\xef][\x80-\xbf]{2}|[\xf0-\xf4][\x80-\xbf]{3}")

PILHA_COMPILADOR = 512 * 1024 * 1024          # pilha da thread que compila (ver compila_com_pilha_grande)


def ler_fonte(dados):
    """Bytes do programa -> (texto, erros). Aceita UTF-8 (com ou sem BOM), UTF-16 com BOM
    e Latin-1; UTF-8 com um byte inválido é erro léxico. Fins de linha de qualquer sistema
    (CR LF, CR) viram LF. A normalização NFC é feita na fase 1."""
    if dados[:2] in (b"\xff\xfe", b"\xfe\xff"):
        texto = dados.decode("utf-16", errors="replace")     # o que sobrar vira caractere inválido
    else:
        try:
            texto = dados.decode("utf-8-sig")
        except UnicodeDecodeError as e:
            if UTF8_MULTIBYTE.search(dados):            # UTF-8 com um byte inválido
                linha = dados[:e.start].count(b"\n") + 1
                return None, [(linha, f"Erro léxico na linha {linha}: o arquivo não está em "
                                      f"UTF-8 (byte 0x{dados[e.start]:02X})")]
            texto = dados.decode("latin-1")             # arquivo todo em Latin-1
    return texto.replace("\r\n", "\n").replace("\r", "\n"), []


def compila_fonte(fonte):
    """Fases 1 a 3. Devolve (árvore, erros); para na primeira fase que tiver erro."""
    fluxo = fase1_lexica.tokens(fonte)
    erros = fase1_lexica.erros_lexicos(fluxo)
    if erros:
        return None, erros
    arvore, erros = fase2_sintatica.analisa(fluxo)
    if erros:
        return None, erros
    sem = Analisador()
    sem.programa(arvore)
    return arvore, sorted(sem.erros, key=lambda e: e[0])


def compila_com_pilha_grande(fonte):
    """Fases 1 a 4 numa thread com 512 MB de pilha. A análise e a tradução são recursivas
    (uma chamada por nível de parênteses ou de bloco): com a pilha normal, um programa muito
    aninhado derrubaria o Python. Devolve (módulo LLVM ou None, erros)."""
    sys.setrecursionlimit(200_000)
    threading.stack_size(PILHA_COMPILADOR)
    resultado = {}

    def tarefa():
        try:
            arvore, erros = compila_fonte(fonte)
            resultado["saida"] = (Gerador().programa(arvore) if not erros else None, erros)
        except RecursionError as ex:             # nem a pilha de 512 MB bastou
            linha = linha_do_aninhamento(ex)
            onde = f" na linha {linha}" if linha else ""
            resultado["saida"] = (None, [(linha or 0, f"Erro sintático{onde}: o programa tem aninhamento "
                                                      "profundo demais (expressões ou blocos aninhados demais)")])
        except BaseException as ex:              # repassado para a thread principal
            resultado["falha"] = ex

    t = threading.Thread(target=tarefa)
    t.start()
    t.join()
    if "falha" in resultado:
        raise resultado["falha"]
    return resultado["saida"]


def linha_do_aninhamento(ex):
    """Linha do trecho mais interno que estava sendo analisado quando a recursão estourou:
    o nó (ctx) da árvore, nas fases 3 e 4, ou o token atual do analisador sintático."""
    linha = None
    tb = ex.__traceback__
    while tb is not None:
        variaveis = tb.tb_frame.f_locals
        ctx, analisador = variaveis.get("ctx"), variaveis.get("self")
        if getattr(ctx, "start", None) is not None:
            linha = ctx.start.line
        elif hasattr(analisador, "getCurrentToken"):
            linha = analisador.getCurrentToken().line
        tb = tb.tb_next
    return linha


def escolhe_backend():
    """clang, se houver (macOS e Linux com clang); senão, o LLVM do llvmlite completo + cc.
    Sem nenhum dos dois, devolve None."""
    clang = shutil.which("clang")
    if clang:
        return ("clang", clang)
    try:
        import llvmlite.binding as llvm
        llvm.initialize_native_target
    except (ImportError, AttributeError):
        return None
    try:
        llvm.initialize()            # exigido por versões antigas do llvmlite; obsoleto nas novas
    except Exception:
        pass
    llvm.initialize_native_target()
    llvm.initialize_native_asmprinter()
    triplo = llvm.get_process_triple()
    maquina = llvm.Target.from_triple(triplo).create_target_machine(reloc="pic", codemodel="default")
    return ("llvmlite", triplo, maquina)


def compilador_c():
    for nome in (os.environ.get("CC"), "cc", "gcc"):
        if nome and shutil.which(nome):
            return nome
    print("Erro interno: nenhum compilador C encontrado (instale clang ou gcc)")
    sys.exit(2)


def gera_executavel(backend, ir_texto, saida):
    """IR -> executável, ligado à biblioteca de execução (ambiente_execucao.c)."""
    with tempfile.TemporaryDirectory() as tmp:
        if backend[0] == "clang":
            ll = os.path.join(tmp, "programa.ll")
            with open(ll, "w", encoding="utf-8") as f:
                f.write(ir_texto)
            cmd = [backend[1], "-O0", "-Wno-override-module", ll, AMBIENTE, "-lm", "-o", saida]
        else:
            import llvmlite.binding as llvm
            modulo = llvm.parse_assembly(ir_texto)
            modulo.verify()
            obj = os.path.join(tmp, "programa.o")
            with open(obj, "wb") as f:
                f.write(backend[2].emit_object(modulo))
            cmd = [compilador_c(), obj, AMBIENTE, "-lm", "-o", saida]
        if sys.platform == "darwin":
            cmd.append("-Wl,-stack_size,0x10000000")    # pilha de 256 MB (o padrão é 8 MB): recursão funda
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            apaga(saida)                                # não deixar o executável antigo no lugar
            print("Erro interno ao gerar o executável:\n" + r.stderr)
            sys.exit(2)


def apaga(arquivo):
    try:
        os.remove(arquivo)
    except OSError:
        pass


def apagar_saidas_antigas(saida):
    """Havendo erro, nenhum executável é gerado: apaga o de uma compilação anterior
    com o mesmo nome (e a sua IR), para que ele não seja executado por engano."""
    apaga(saida)
    apaga(saida + ".ll")


def main(argv):
    saida = "programa"
    if len(argv) == 2 and argv[0] == "-o":
        saida = argv[1]
    elif argv:
        sys.stderr.write("uso: ./quipo [-o nome] < programa.qpo\n")
        return 2
    fonte, erros = ler_fonte(sys.stdin.buffer.read())
    if not erros:
        modulo, erros = compila_com_pilha_grande(fonte)
    if erros:
        vistos = set()
        for _, msg in erros:
            if msg not in vistos:
                vistos.add(msg)
                print(msg)
        apagar_saidas_antigas(saida)
        return 1
    backend = escolhe_backend()                              # None: sem clang nem llvmlite
    if backend is not None and backend[0] == "clang":
        r = subprocess.run([backend[1], "-dumpmachine"], capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip():
            modulo.triple = r.stdout.strip()                 # ex.: arm64-apple-darwin24.0.0
    elif backend is not None:
        modulo.triple = backend[1]
        modulo.data_layout = str(backend[2].target_data)     # no macOS, dá o '_' na frente dos símbolos
    ir_texto = str(modulo)
    with open(saida + ".ll", "w", encoding="utf-8") as f:
        f.write(ir_texto)
    print(ir_texto)
    sys.stdout.flush()
    if backend is None:                                      # a IR saiu, mas não há como montar o executável
        apaga(saida)
        print("Erro interno: a IR foi gravada em " + saida + ".ll, mas não foi encontrado o clang para "
              "gerar o executável (macOS: xcode-select --install; Linux: sudo apt install clang) "
              "nem o llvmlite completo (pip install llvmlite)")
        return 2
    gera_executavel(backend, ir_texto, saida)
    return 0


if __name__ == "__main__":
    try:
        codigo = main(sys.argv[1:])
    except SystemExit:
        raise
    except Exception as ex:                       # rede de segurança: nunca mostrar o rastro do Python
        print(f"Erro interno do compilador: {type(ex).__name__}: {ex}")
        codigo = 2
    sys.exit(codigo)
