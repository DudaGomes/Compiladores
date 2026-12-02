// Quipo — analisador léxico (ANTLR 4)
// Especificação da Linguagem.
//
// Palavras reservadas não distinguem maiúsculas nem sinais diacríticos
// (acento, til, cedilha, trema). Isso é feito aqui mesmo, com fragmentos
// por letra, para a gramática não depender de código da linguagem-alvo.
// O código-fonte deve chegar normalizado em NFC.
// Nomes (ID) são comparados ignorando caixa e diacríticos na análise
// semântica, não aqui.

lexer grammar QuipoLexer;

// ---------------------------------------------------------------- palavras reservadas

INTEIRO    : I_ N_ T_ E_ I_ R_ O_ ;
REAL       : R_ E_ A_ L_ ;
TEXTO_KW   : T_ E_ X_ T_ O_ ;
LOGICO     : L_ O_ G_ I_ C_ O_ ;
FILEIRA    : F_ I_ L_ E_ I_ R_ A_ ;
FICHA      : F_ I_ C_ H_ A_ ;
TIPO       : T_ I_ P_ O_ ;

EH         : [éÉ] | E_ H_ ;       // é, eh (o 'e' sem acento é um nome comum)
VALE       : V_ A_ L_ E_ ;
FIXO       : F_ I_ X_ O_ ;
EM         : E_ M_ ;
DE         : D_ E_ ;
ATE        : A_ T_ E_ ;

RECEBE     : R_ E_ C_ E_ B_ E_ ;

QUANDO     : Q_ U_ A_ N_ D_ O_ ;
CONTRARIO  : C_ O_ N_ T_ R_ A_ R_ I_ O_ ;
CONFORME   : C_ O_ N_ F_ O_ R_ M_ E_ ;
SENDO      : S_ E_ N_ D_ O_ ;
DURANTE    : D_ U_ R_ A_ N_ T_ E_ ;
CONTE      : C_ O_ N_ T_ E_ ;
PULANDO    : P_ U_ L_ A_ N_ D_ O_ ;
BASTA      : B_ A_ S_ T_ A_ ;

RECEITA    : R_ E_ C_ E_ I_ T_ A_ ;
USA        : U_ S_ A_ ;
MUDA       : M_ U_ D_ A_ ;
DA         : D_ A_ ;
EXIGE      : E_ X_ I_ G_ E_ ;
GARANTE    : G_ A_ R_ A_ N_ T_ E_ ;
DEVOLVA    : D_ E_ V_ O_ L_ V_ A_ ;
DEVOLVIDO  : D_ E_ V_ O_ L_ V_ I_ D_ O_ ;

COM        : C_ O_ M_ ;
CASAS      : C_ A_ S_ A_ S_ ;
CASA       : C_ A_ S_ A_ ;

VERDADE    : V_ E_ R_ D_ A_ D_ E_ ;
MENTIRA    : M_ E_ N_ T_ I_ R_ A_ ;

QUOCIENTE  : Q_ U_ O_ C_ I_ E_ N_ T_ E_ ;
RESTO      : R_ E_ S_ T_ O_ ;


// ---------------------------------------------------------------- operadores lógicos

OP_E       : '.' E_ '.' ;
OP_OU      : '.' O_ U_ '.' ;
OP_NAO     : '.' N_ A_ O_ '.' ;
OP_PONTO_INVALIDO : '.' LETRA+ '.' ;    // .and., .not. etc.: erro com sugestão

// ---------------------------------------------------------------- delimitadores e operadores

ABRE       : '<<' ;
FECHA      : '>>' ;
MENOR_IG   : '<=' ;
MAIOR_IG   : '>=' ;
MENOR      : '<' ;
MAIOR      : '>' ;
DIFERENTE  : '~=' ;
IGUAL      : '=' ;
MAIS       : '+' ;
MENOS      : '-' ;
VEZES      : '*' ;
BARRA      : '/' ;
POTENCIA   : '^' ;
APAR       : '(' ;
FPAR       : ')' ;
ACOL       : '[' ;
FCOL       : ']' ;
VIRGULA    : ',' ;
ARROBA     : '@' ;
DOIS_PONTOS: ':' ;

// ---------------------------------------------------------------- literais e nomes

ERRO_CIENTIFICO : DIGITO+ ( '.' DIGITO+ )? [eE] [+-]? DIGITO+ ;
REAL_LIT   : DIGITO+ '.' DIGITO+ ;
INT_LIT    : DIGITO+ ;
TEXTO_LIT  : '"' ( ESCAPE | ~["\\\r\n] )* '"' ;
ERRO_TEXTO : '"' ( '\\' ~[\r\n] | ~["\\\r\n] )* '"'?  ;   // escape inválido ou aspas sem fechar
ID         : ( LETRA | '_' ) ( LETRA | DIGITO | '_' )* ;

// ---------------------------------------------------------------- símbolos de outras linguagens

ERRO_SIMBOLO
    : '==' | '!=' | '<>' | '&&' | '||' | '!' | '{' | '}' | ';' | ':=' | '%' | '..'
    ;

// ---------------------------------------------------------------- espaços, linhas, comentários

NL         : ( '\r'? '\n' )+ ;
COMENTARIO : '#' ~[\r\n]* -> skip ;
ESPACO     : [ \t\f]+ -> skip ;

ERRO_CARACTERE : . ;

// ---------------------------------------------------------------- fragmentos

fragment ESCAPE : '\\' [nt"\\] ;
fragment DIGITO : [0-9] ;
fragment LETRA  : [\p{L}] ;

fragment A_ : [aAáàâãäÁÀÂÃÄ] ;
fragment B_ : [bB] ;
fragment C_ : [cCçÇ] ;
fragment D_ : [dD] ;
fragment E_ : [eEéèêëÉÈÊË] ;
fragment F_ : [fF] ;
fragment G_ : [gG] ;
fragment H_ : [hH] ;
fragment I_ : [iIíìîïÍÌÎÏ] ;
fragment L_ : [lL] ;
fragment M_ : [mM] ;
fragment N_ : [nNñÑ] ;
fragment O_ : [oOóòôõöÓÒÔÕÖ] ;
fragment P_ : [pP] ;
fragment Q_ : [qQ] ;
fragment R_ : [rR] ;
fragment S_ : [sS] ;
fragment T_ : [tT] ;
fragment U_ : [uUúùûüÚÙÛÜ] ;
fragment V_ : [vV] ;
fragment X_ : [xX] ;
