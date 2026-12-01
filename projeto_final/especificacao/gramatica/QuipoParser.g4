// Quipo — especificação sintática (versão 1)
parser grammar QuipoParser;
options { tokenVocab = QuipoLexer; }

programa    : NL* ( item ( NL+ item )* )? NL* EOF ;
item        : declTipo | declFicha | declReceita | sentenca ;

// ---------- declarações globais de tipo ----------
declTipo    : TIPO ID EH tipoNumerico DE limiteNum ATE limiteNum ;           // tipo com faixa
tipoNumerico: T_INTEIRO | T_REAL ;
limiteNum   : MENOS? ( INT_LIT | REAL_LIT ) | ID ;
declFicha   : FICHA ID ABRE NL* campo ( NL+ campo )* NL* FECHA ;
campo       : ID EH tipo ;

// ---------- receitas ----------
declReceita : RECEITA ID ( USA param ( VIRG param )* )? ( DA tipoRetorno )? ( EXIGE expr )? bloco ;
param       : ID EH tipo ;
tipoRetorno : tipoBasico | ID ;                                             // ID = tipo com faixa
bloco       : ABRE NL* ( sentenca ( NL+ sentenca )* )? NL* FECHA ;

// ---------- sentenças ----------
sentenca    : declaracao | atribuicao | chamada | condicional | durante | conte | interrupcao | retorno ;
declaracao  : ID EH tipo ( VALE expr | FIXO EM literal )? ;
literal     : MENOS? ( INT_LIT | REAL_LIT ) | TEXTO_LIT | VERDADE | MENTIRA ;
tipo        : tipoBasico | FILEIRA limite ATE limite DE tipoElem | ID ;
limite      : MENOS? INT_LIT | ID ;
tipoElem    : tipoBasico | ID ;
tipoBasico  : T_INTEIRO | T_REAL | T_TEXTO | T_LOGICO ;

atribuicao  : alvo RECEBE expr ;
alvo        : ID seletor* ;
seletor     : ARROBA indice | DOISP ID ;
indice      : MENOS? INT_LIT | ID | APAR expr FPAR ;
condicional : QUANDO expr bloco ( NL* CONTRARIO ( condicional | bloco ) )? ;
durante     : DURANTE expr bloco ;
conte       : CONTE ID EM expr ATE expr ( PULANDO MENOS? INT_LIT )? bloco ;
interrupcao : BASTA ;
retorno     : DEVOLVA expr? ;
chamada     : ID ACOL ( argumento ( VIRG argumento )* )? FCOL ;
argumento   : expr ( COM INT_LIT CASAS )? ;

// ---------- expressões: da precedência mais fraca para a mais forte ----------
expr        : ou ;
ou          : e ( OU_LOG e )* ;
e           : nao ( E_LOG nao )* ;
nao         : NAO nao | igualdade ;
igualdade   : relacional ( ( IGUAL | DIF ) relacional )? ;
relacional  : aditiva ( ( MENOR | MENORIG | MAIOR | MAIORIG ) aditiva )? ;
aditiva     : mult ( ( MAIS | MENOS ) mult )* ;
mult        : unaria ( ( VEZES | BARRA | QUOCIENTE | RESTO ) unaria )* ;
unaria      : MENOS unaria | potencia ;
potencia    : posfixa ( POT unaria )? ;
posfixa     : primaria seletor* ;
primaria    : INT_LIT | REAL_LIT | TEXTO_LIT | VERDADE | MENTIRA | chamada | ID | APAR expr FPAR ;
