// =====================================================================
//  ANALISADOR LÉXICO — Tarefa 07 (DC/CCN042 Compiladores — UFPI)
//
//  Especificação dos tokens da linguagem fonte, escrita para o ANTLR 4.
//  O ANTLR gera a partir deste arquivo o analisador léxico (gerado/
//  LinguagemLexer.py). Regras de desempate do ANTLR:
//    1. vence o lexema mais longo  ('==' ganha de '=', 'iff' é ID);
//    2. em lexemas de mesmo tamanho, vence a regra escrita primeiro
//       (por isso as palavras reservadas vêm antes de ID).
// =====================================================================    
lexer grammar LinguagemLexer;

// ---------- palavras reservadas ----------
INT    : 'int' ;
BOOL   : 'bool' ;
IF     : 'if' ;
THEN   : 'then' ;
ELSE   : 'else' ;
TRUE   : 'true' ;
FALSE  : 'false' ;
DEFINE : 'define' ;     // declaração de função   (livro, seção 6.9)
RETURN : 'return' ;
RECORD : 'record' ;     // declaração de registro (livro, seção 6.3)
// 'print' NÃO é palavra reservada: é uma função embutida, pré-declarada
// na tabela de símbolos global (ver semantico.py).

// ---------- identificadores e números ----------
ID  : [a-zA-Z_] [a-zA-Z_0-9]* ;
NUM : [0-9]+ ;

// ---------- operadores ----------
EQ     : '==' ;
NE     : '!=' ;
GE     : '>=' ;
LE     : '<=' ;
GT     : '>' ;
LT     : '<' ;
ASSIGN : '=' ;
PLUS   : '+' ;
MINUS  : '-' ;
TIMES  : '*' ;
DIVIDE : '/' ;
NOT    : '!' ;
#ANTLR pega o lexema mais longo, vira um token so
// ---------- delimitadores ----------
LPAREN : '(' ;
RPAREN : ')' ;
LBRACE : '{' ;
RBRACE : '}' ;
LBRACK : '[' ;
RBRACK : ']' ;
COMMA  : ',' ;
SEMI   : ';' ;
DOT    : '.' ;

// A quebra de linha é um token: cada linha contém uma sentença (como na
// Tarefa 06). Aceita '\n' (macOS/Linux) e '\r\n' (Windows).
NEWLINE : '\r'? '\n' ;

// Descartados: espaços, tabs , '\r' solto e comentários '#'.
WS      : [ \t\r]+ -> skip ;
COMMENT : '#' ~[\r\n]* -> skip ;
