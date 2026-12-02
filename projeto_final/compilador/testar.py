"""Executa todos os exemplos de exemplos/ e confere os resultados.

Estrutura:  exemplos/<nível>/ok/<nome>.qpo     programa correto
                                 <nome>.in      entrada do programa (opcional)
                                 <nome>.esperado  saída esperada do programa
            exemplos/<nível>/erro/<nome>.qpo   programa com erro de compilação
                                 <nome>.esperado  mensagens de erro esperadas

Para um exemplo 'ok': compila (fonte pela entrada padrão), exige código 0 e a
IR LLVM impressa na saída padrão, executa o programa com <nome>.in e compara a
saída (padrão e de erro, juntas: os erros de execução vão para a saída de erro)
com <nome>.esperado. O programa precisa terminar com código 0, ou com 1 se o
.esperado tem "Erro de execução" (erro de execução esperado).
Para um exemplo 'erro': compila e exige código 1 e as mensagens esperadas.
Todo exemplo precisa ter o .esperado; o .in é opcional. A compilação tem até
60 s e a execução até 10 s (um laço infinito vira falha, não trava o teste).

Uso:  python3 testar.py            todos os exemplos
      python3 testar.py iniciante  só um nível
"""
import glob
import os
import subprocess
import sys
import tempfile

BASE = os.path.dirname(os.path.abspath(__file__))
COMPILADOR = os.path.join(BASE, 'quipo.py')


def ler(caminho, padrao=''):
    try:
        with open(caminho, encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return padrao


def testar(fonte, temp):
    raiz = os.path.splitext(fonte)[0]
    nome = os.path.basename(raiz)
    tipo = os.path.basename(os.path.dirname(fonte))          # ok ou erro
    exe = os.path.join(temp, nome)
    if not os.path.exists(raiz + '.esperado'):
        return False, 'falta o arquivo .esperado'
    try:
        with open(fonte, 'rb') as f:
            r = subprocess.run([sys.executable, COMPILADOR, '-o', exe], stdin=f,
                               capture_output=True, text=True, cwd=temp, timeout=60)
    except subprocess.TimeoutExpired:
        return False, 'a compilação passou de 60 s'
    esperado = ler(raiz + '.esperado')
    if tipo == 'erro':
        if r.returncode != 1:
            return False, f'esperava erro de compilação (código 1), obteve {r.returncode}'
        if r.stdout.strip() != esperado.strip():
            return False, f'mensagens diferentes:\n  obtido:   {r.stdout.strip()}\n  esperado: {esperado.strip()}'
        return True, r.stdout.strip().splitlines()[0]
    if r.returncode != 0:
        return False, 'não compilou:\n  ' + r.stdout.strip()[:500]
    if 'define i32 @"main"()' not in r.stdout:
        return False, 'compilou, mas não imprimiu a linguagem intermediária (LLVM IR) na saída padrão'
    # a saída de erro entra junto: os erros de execução são escritos nela
    try:
        p = subprocess.run([exe], input=ler(raiz + '.in'), stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                           text=True, timeout=10)
    except subprocess.TimeoutExpired:
        return False, 'a execução passou de 10 s (laço infinito?)'
    if p.stdout != esperado:
        return False, f'saída diferente:\n  obtido:   {p.stdout!r}\n  esperado: {esperado!r}'
    codigo = 1 if 'Erro de execução' in esperado else 0
    if p.returncode != codigo:
        return False, f'código de saída {p.returncode}, esperado {codigo}'
    return True, ('erro de execução, código 1' if codigo else '')


def main():
    filtro = sys.argv[1] if len(sys.argv) > 1 else ''
    fontes = sorted(glob.glob(os.path.join(BASE, 'exemplos', '*', '*', '*.qpo')))
    fontes = [f for f in fontes if filtro in f]
    if not fontes:
        print(f'Nenhum exemplo encontrado para o filtro {filtro!r}.')
        return 1
    falhas = 0
    with tempfile.TemporaryDirectory() as temp:
        for f in fontes:
            ok, info = testar(f, temp)
            rel = os.path.relpath(f, os.path.join(BASE, 'exemplos'))
            falhas += not ok
            print(f"{'OK    ' if ok else 'FALHOU'} {rel}" + (f'   {info}' if info and ok else ''))
            if not ok:
                print('       ' + info)
    print(f'\nTotal: {len(fontes)} exemplos, {falhas} falha(s).')
    return 1 if falhas else 0


if __name__ == '__main__':
    sys.exit(main())
