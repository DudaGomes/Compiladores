#!/usr/bin/env python3
"""Compilador da Quipo.

Uso:
    ./quipo [-o nome] < programa.qpo

Lê o programa da entrada padrão e passa pelas fases:

    fonte ─► fase1_lexica ─► fase2_sintatica ─► fase3_semantica ─► fase4_gerador_llvm ─► clang
             (tokens)        (árvore)           (árvore anotada)    (LLVM IR)              (executável)

Saída padrão:
  - se houver erro: cada erro léxico, sintático ou semântico com a linha
    (código de saída 1; nada é gerado);
  - se não houver erro: o código intermediário LLVM IR (gravado também em
    <nome>.ll), e o executável ./programa ou ./<nome> é gerado.
"""
import os
import shutil
import subprocess
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)                                 # antlr4/ embutido
sys.path.insert(1, os.path.join(AQUI, "gerado"))          # analisadores gerados pelo ANTLR
sys.path.append(os.path.join(AQUI, "vendor"))            # llvmlite.ir embutido (se não houver o do pip)

import fase1_lexica  # noqa: E402
import fase2_sintatica  # noqa: E402
from fase3_semantica import Analisador  # noqa: E402
from fase4_gerador_llvm import Gerador  # noqa: E402

AMBIENTE = os.path.join(AQUI, "ambiente_execucao.c")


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


def escolhe_backend():
    """clang, se houver (macOS e Linux com clang); senão, o LLVM do llvmlite completo + cc."""
    clang = shutil.which("clang")
    if clang:
        return ("clang", clang)
    try:
        import llvmlite.binding as llvm
        llvm.initialize_native_target
    except (ImportError, AttributeError):
        print("Erro interno: não foi encontrado o clang (macOS: xcode-select --install; "
              "Linux: sudo apt install clang) nem o llvmlite completo (pip install llvmlite)")
        sys.exit(2)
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
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            print("Erro interno ao gerar o executável:\n" + r.stderr)
            sys.exit(2)


def main(argv):
    saida = "programa"
    if len(argv) == 2 and argv[0] == "-o":
        saida = argv[1]
    elif argv:
        sys.stderr.write("uso: ./quipo [-o nome] < programa.qpo\n")
        return 2
    fonte = sys.stdin.buffer.read().decode("utf-8", errors="replace")
    arvore, erros = compila_fonte(fonte)
    if erros:
        vistos = set()
        for _, msg in erros:
            if msg not in vistos:
                vistos.add(msg)
                print(msg)
        return 1
    modulo = Gerador().programa(arvore)
    backend = escolhe_backend()
    if backend[0] == "clang":
        r = subprocess.run([backend[1], "-dumpmachine"], capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip():
            modulo.triple = r.stdout.strip()                 # ex.: arm64-apple-darwin24.0.0
    else:
        modulo.triple = backend[1]
        modulo.data_layout = str(backend[2].target_data)     # no macOS, dá o '_' na frente dos símbolos
    ir_texto = str(modulo)
    with open(saida + ".ll", "w", encoding="utf-8") as f:
        f.write(ir_texto)
    print(ir_texto)
    sys.stdout.flush()
    gera_executavel(backend, ir_texto, saida)
    return 0


if __name__ == "__main__":
    sys.setrecursionlimit(20000)
    try:
        codigo = main(sys.argv[1:])
    except SystemExit:
        raise
    except Exception as ex:                       # rede de segurança: nunca mostrar o rastro do Python
        print(f"Erro interno do compilador: {type(ex).__name__}: {ex}")
        codigo = 2
    sys.exit(codigo)
