// Quipo — especificação léxica (versão 1)
// O compilador normaliza o código-fonte para Unicode NFC antes da análise léxica.
lexer grammar QuipoLexer;

// ---------- palavras reservadas (as formas com e sem acento são o mesmo token) ----------
T_INTEIRO : 'inteiro' ;
T_REAL    : 'real' ;
T_TEXTO   : 'texto' ;
T_LOGICO  : 'logico' | 'lógico' ;
FILEIRA   : 'fileira' ;
FICHA     : 'ficha' ;
TIPO      : 'tipo' ;
ATE       : 'até' | 'ate' ;
EH        : 'é' | 'eh' ;
VALE      : 'vale' ;
FIXO      : 'fixo' ;
EM        : 'em' ;
DE        : 'de' ;
RECEBE    : 'recebe' ;
QUANDO    : 'quando' ;
CONTRARIO : 'contrario' | 'contrário' ;
DURANTE   : 'durante' ;
CONTE     : 'conte' ;
PULANDO   : 'pulando' ;
BASTA     : 'basta' ;
RECEITA   : 'receita' ;
USA       : 'usa' ;
DA        : 'dá' | 'da' ;
EXIGE     : 'exige' ;
DEVOLVA   : 'devolva' ;
COM       : 'com' ;
CASAS     : 'casas' | 'casa' ;
VERDADE   : 'verdade' ;
MENTIRA   : 'mentira' ;
QUOCIENTE : 'quociente' ;
RESTO     : 'resto' ;

// ---------- símbolos de outras linguagens: reconhecidos só para dar erro léxico com dica ----------
HABITO : '==' | '!=' | '&&' | '||' | '!' | '{' | '}' | ';' | ':=' | '%' | '..' | '~' | '/\\' | '\\/' ;

// ---------- delimitadores e operadores ----------
ABRE    : '<<' ;
FECHA   : '>>' ;
DIF     : '~=' ;
NAO     : '.nao.' | '.não.' ;
E_LOG   : '.e.' ;
OU_LOG  : '.ou.' ;
MENORIG : '<=' ;
MAIORIG : '>=' ;
MENOR   : '<' ;
MAIOR   : '>' ;
IGUAL   : '=' ;
MAIS    : '+' ;
MENOS   : '-' ;
VEZES   : '*' ;
BARRA   : '/' ;
POT     : '^' ;
ACOL    : '[' ;
FCOL    : ']' ;
APAR    : '(' ;
FPAR    : ')' ;
VIRG    : ',' ;
ARROBA  : '@' ;
DOISP   : ':' ;

// ---------- literais e identificadores ----------
REAL_LIT     : [0-9]+ '.' [0-9]+ ;
INT_LIT      : [0-9]+ ;
TEXTO_LIT    : '"' ( '\\' [nt"\\] | ~["\\\r\n] )* '"' ;
TEXTO_ABERTO : '"' ( '\\' [nt"\\] | ~["\\\r\n] )* ;    // erro léxico: texto sem fechamento ou escape inválido
ID           : [\p{L}_] [\p{L}\p{Nd}_]* ;

COMENTARIO : '#' ~[\n]* -> skip ;
NL         : '\n' ;
ESPACO     : [ \t\r]+ -> skip ;
ERRO       : . ;                                       // erro léxico: símbolo inválido
