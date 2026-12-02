// Quipo — analisador sintático (ANTLR 4)
// Segue o Apêndice A da Especificação da Linguagem.
// Restrições que a gramática não expressa (expressões estáticas, tipos,
// escopo, muda, fatias só como argumento etc.) ficam na análise semântica.

parser grammar QuipoParser;

options { tokenVocab = QuipoLexer; }

// ---------------------------------------------------------------- programa

programa
    : NL* ( item ( NL+ item )* )? NL* EOF
    ;

item
    : declTipo
    | declFicha
    | declReceita
    | sentenca
    ;

declTipo
    : TIPO ID EH ( INTEIRO | REAL ) expr ATE expr
    ;

declFicha
    : FICHA ID NL* ABRE NL* campo ( NL+ campo )* NL* FECHA
    ;

campo
    : ID EH tipo
    ;

declReceita
    : RECEITA ID ( USA param ( VIRGULA param )* )? ( DA tipoBase )?
      ( EXIGE expr )? ( GARANTE expr )? NL* bloco
    ;

param
    : MUDA? ID EH ( tipo | FILEIRA DE tipoBase )
    ;

bloco
    : ABRE NL* ( sentenca ( NL+ sentenca )* )? NL* FECHA
    ;

// ---------------------------------------------------------------- sentenças

sentenca
    : declaracao
    | atribuicao
    | chamada
    | condicional
    | conforme
    | durante
    | conte
    | interrupcao
    | retorno
    ;

declaracao
    : ID EH tipo ( VALE expr | FIXO EM expr )?
    ;

tipo
    : tipoBase                                  # tipoSimples
    | FILEIRA expr ATE expr DE tipoBase         # tipoFileira
    ;

tipoBase
    : INTEIRO
    | REAL
    | TEXTO_KW
    | LOGICO
    | ID
    ;

atribuicao
    : alvo RECEBE expr
    ;

alvo
    : ID seletor*
    ;

seletor
    : ARROBA INT_LIT                                 # indiceInteiro
    | ARROBA ID                                      # indiceNome
    | ARROBA MENOS INT_LIT                           # indiceInteiroNegativo
    | ARROBA MENOS ID                                # indiceNomeNegativo
    | ARROBA APAR expr FPAR                          # indiceExpr
    | ARROBA APAR expr ATE expr FPAR                 # fatia
    | DOIS_PONTOS ID                                 # campoFicha
    ;

condicional
    : QUANDO expr NL* bloco ( NL* CONTRARIO NL* ( condicional | bloco ) )?
    ;

conforme
    : CONFORME expr NL* ABRE NL* ramo ( NL+ ramo )*
      ( NL* CONTRARIO NL* bloco )? NL* FECHA
    ;

ramo
    : SENDO opcao ( VIRGULA opcao )* NL* bloco
    ;

opcao
    : expr ( ATE expr )?
    ;

durante
    : DURANTE expr NL* bloco
    ;

conte
    : CONTE ID EM expr ATE expr ( PULANDO expr )? NL* bloco
    ;

interrupcao
    : BASTA ( QUANDO expr )?
    ;

retorno
    : DEVOLVA expr?
    ;

chamada
    : ID ACOL ( argumento ( VIRGULA argumento )* )? FCOL
    ;

argumento
    : expr ( COM expr ( CASAS | CASA ) )?
    ;

// ---------------------------------------------------------------- expressões
// Da precedência mais fraca para a mais forte (tabela do Item II).

expr
    : ou
    ;

ou
    : e ( OP_OU e )*
    ;

e
    : nao ( OP_E nao )*
    ;

nao
    : OP_NAO nao
    | igualdade
    ;

igualdade
    : relacional ( ( IGUAL | DIFERENTE ) relacional )?
    ;

relacional
    : aditiva ( ( MENOR | MENOR_IG | MAIOR | MAIOR_IG ) aditiva )?
    ;

aditiva
    : mult ( ( MAIS | MENOS ) mult )*
    ;

mult
    : unaria ( ( VEZES | BARRA | QUOCIENTE | RESTO ) unaria )*
    ;

unaria
    : MENOS unaria
    | potencia
    ;

potencia
    : posfixa ( POTENCIA unaria )?
    ;

posfixa
    : primaria seletor*
    ;

primaria
    : INT_LIT
    | REAL_LIT
    | TEXTO_LIT
    | VERDADE
    | MENTIRA
    | DEVOLVIDO
    | chamada
    | ID
    | APAR expr FPAR
    ;
