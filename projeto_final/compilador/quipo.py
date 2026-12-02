"""Compilador da linguagem Quipo.

Uso (o código-fonte vem da ENTRADA PADRÃO):

    ./quipo < programa.qpo                 compila e gera o executável ./programa
    ./quipo -o media < media.qpo           escolhe o nome do executável
    ./programa < entrada.txt               executa o programa compilado

Saída padrão:
  - se houver erro: as mensagens "Erro léxico|sintático|semântico na linha N: ...";
  - se não houver erro: o código intermediário LLVM IR (gravado também em <nome>.ll).

Código de retorno: 0 sucesso, 1 erro de compilação, 2 erro interno.

    fonte ─► fase1_lexica ─► fase2_sintatica ─► fase3_semantica ─► fase4_gerador_llvm ─► clang
             (tokens)        (árvore)           (árvore anotada)   (LLVM IR)              (executável)
"""
import os
import re
import shutil
import subprocess
import sys
import threading
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # antlr4/ embutido
if hasattr(sys, 'set_int_max_str_digits'):      # Python 3.11+: int() de literais com
    sys.set_int_max_str_digits(0)               # milhares de dígitos (o léxico os rejeita)

# Sequências UTF-8 de mais de um byte: se existem, o arquivo é UTF-8 com um byte ruim.
UTF8_MULTIBYTE = re.compile(rb'[\xc2-\xdf][\x80-\xbf]|[\xe0-\xef][\x80-\xbf]{2}|[\xf0-\xf4][\x80-\xbf]{3}')

import fase1_lexica                                    # noqa: E402
import fase2_sintatica                                 # noqa: E402
from erros import ErroCompilacao                       # noqa: E402
from fase3_semantica import AnalisadorSemantico        # noqa: E402
from fase4_gerador_llvm import GeradorLLVM             # noqa: E402


def compilar(texto):
    """Executa as quatro fases e devolve o LLVM IR (ou lança ErroCompilacao)."""
    tokens = fase1_lexica.analisar(texto)
    arvore = fase2_sintatica.analisar(tokens)
    erros = AnalisadorSemantico().analisar(arvore)
    if erros:
        raise ErroCompilacao([f"Erro semântico na linha {n}: {m}" for n, m in erros])
    return GeradorLLVM().gerar(arvore)


def ler_fonte():
    """Lê o programa da entrada padrão (UTF-8, UTF-16 ou Latin-1; fim de linha de qualquer sistema)."""
    dados = sys.stdin.buffer.read()
    if dados[:2] in (b'\xff\xfe', b'\xfe\xff'):
        texto = dados.decode('utf-16')
    else:
        try:
            texto = dados.decode('utf-8-sig')
        except UnicodeDecodeError as e:
            if UTF8_MULTIBYTE.search(dados):            # UTF-8 com um byte inválido
                linha = dados[:e.start].count(b'\n') + 1
                raise ErroCompilacao([f"Erro léxico na linha {linha}: o arquivo não está em "
                                      f"UTF-8 (byte 0x{dados[e.start]:02X})"])
            texto = dados.decode('latin-1')             # arquivo todo em Latin-1
    texto = texto.replace('\r\n', '\n').replace('\r', '\n')
    return unicodedata.normalize('NFC', texto)


def compilar_com_pilha_grande(texto):
    """A análise é recursiva: programas muito aninhados precisam de pilha maior,
    por isso a compilação roda numa thread com 512 MB de pilha."""
    sys.setrecursionlimit(200000)
    threading.stack_size(512 * 1024 * 1024)
    resultado = {}

    def tarefa():
        try:
            resultado['ir'] = compilar(texto)
        except BaseException as e:                     # repassado para a thread principal
            resultado['erro'] = e

    t = threading.Thread(target=tarefa)
    t.start()
    t.join()
    if 'erro' in resultado:
        raise resultado['erro']
    return resultado['ir']


def gerar_executavel(arq_ll, nome):
    """Chama o clang sobre o LLVM IR. Devolve None ou a mensagem de erro."""
    clang = shutil.which('clang')
    if clang is None:
        return "Erro interno: o clang não foi encontrado (no macOS: xcode-select --install)"
    cmd = [clang, '-O0', '-Wno-override-module', arq_ll, '-o', nome, '-lm']
    if sys.platform == 'darwin':
        cmd.append('-Wl,-stack_size,0x10000000')       # pilha de 256 MB para fileiras locais
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        return "Erro interno ao gerar o executável:\n" + r.stderr
    return None


def apagar_saidas_antigas(nome):
    """Havendo erro, nenhum executável é gerado: apaga o de uma compilação anterior
    com o mesmo nome, para que ele não seja executado por engano."""
    for arquivo in (nome, nome + '.ll'):
        try:
            os.remove(arquivo)
        except OSError:
            pass


def main():
    args = sys.argv[1:]
    nome = 'programa'
    if args[:1] == ['-o'] and len(args) == 2:
        nome = args[1]
    elif args:
        print("Uso: ./quipo [-o nome] < programa.qpo")
        return 2
    try:
        ir = compilar_com_pilha_grande(ler_fonte())
    except ErroCompilacao as e:
        for m in e.mensagens:
            print(m)
        apagar_saidas_antigas(nome)
        return 1
    except RecursionError:                             # nem a pilha de 512 MB bastou
        print("Erro sintático: o programa tem aninhamento profundo demais "
              "(expressões ou blocos aninhados demais)")
        apagar_saidas_antigas(nome)
        return 1
    except Exception as e:                             # falha do próprio compilador
        print(f"Erro interno do compilador: {type(e).__name__}: {e}")
        return 2
    arq_ll = nome + '.ll'
    with open(arq_ll, 'w', encoding='utf-8') as f:
        f.write(ir)
    erro = gerar_executavel(arq_ll, nome)
    if erro:
        print(erro)
        return 2
    sys.stdout.write(ir)
    return 0


if __name__ == '__main__':
    sys.exit(main())
