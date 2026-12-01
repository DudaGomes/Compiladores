#!/bin/sh
# Regera o analisador léxico e o sintático (Python) a partir das gramáticas
# ANTLR. Só é preciso depois de alterar um arquivo .g4; os arquivos gerados
# já acompanham o projeto (pasta gerado/). Requer Java 11 ou mais novo.
cd "$(dirname "$0")" || exit 1
java -jar ferramentas/antlr-4.13.2-complete.jar \
     -Dlanguage=Python3 -visitor -no-listener \
     -o gerado -Xexact-output-dir \
     gramatica/QuipoLexer.g4 gramatica/QuipoParser.g4 || exit 1
touch gerado/__init__.py
echo "Analisadores gerados em gerado/"
