// =====================================================================
//  ANALISADOR SINTÁTICO — Tarefa 07 (DC/CCN042 Compiladores — UFPI)
//
//  Gramática da linguagem fonte, escrita para o ANTLR 4. O ANTLR gera a
//  partir deste arquivo o analisador sintático (gerado/LinguagemParser.py)
//  e a classe-base do visitante usado na análise semântica e na geração
//  de código.
//
//  Estende a gramática da Tarefa 06 com:
//    - declaração de várias variáveis:   int a, b, c
//    - vetores:     int[10] v      v[i]        (livro, seções 6.3 e 6.4)
//    - registros:   record {int id; bool ok} tag      tag x      x.id
//    - funções:     define int f(int a, bool b) { ... }   f(1, true)
//                   return expr                      (livro, seção 6.9)
//    - print(int):  função embutida, chamada como qualquer função
// =====================================================================
parser grammar LinguagemParser;

options { tokenVocab = LinguagemLexer; }

// ===================== PROGRAMA =====================
// Um programa é uma sequência de itens globais, um por linha; linhas em
// branco são permitidas.
programa
    : (itemGlobal? NEWLINE)* itemGlobal? EOF
    ;

itemGlobal
    : declVariaveis          // variável global
    | declRegistro           // tipo registro
    | declFuncao             // função
    ;

// ===================== DECLARAÇÕES =====================
// D -> T id , id , ...      (vários identificadores com o mesmo tipo)
declVariaveis
    : tipo ID (COMMA ID)*
    ;

// T -> B C | nome_registro C        C -> [num] C | ε   (livro, Fig. 6.15)
tipo
    : tipoBase dimensoes?    # tipoPrimitivo
    | ID dimensoes?          # tipoNomeado     // nome de um registro
    ;
#pode ser int ou bool , matriz, vetor
tipoBase
    : INT
    | BOOL
    ;

dimensoes
    : (LBRACK NUM RBRACK)+
    ;

// record { D } nome         (campos separados por ';' ou quebra de linha)
declRegistro
    : RECORD LBRACE sepCampo* campo (sepCampo+ campo)* sepCampo* RBRACE ID
    ;   

campo
    : tipo ID (COMMA ID)*
    ;

sepCampo
    : SEMI
    | NEWLINE
    ;

// D -> define T id ( F ) { S }      F -> T id , F | ε   (livro, seção 6.9)
declFuncao
    : DEFINE tipoBase ID LPAREN parametros? RPAREN bloco
    ;

parametros
    : parametro (COMMA parametro)*
    ;

parametro
    : tipoBase ID
    ;

// Corpo da função: uma sentença por linha, entre chaves.
bloco
    : LBRACE (comando? NEWLINE)* comando? RBRACE
    ;

// ===================== SENTENÇAS =====================
comando
    : declVariaveis
    | atribuicao
    | condicional
    | chamada
    | retorno
    ;

// L = E      onde L é um id, um elemento de vetor ou um campo de registro
atribuicao
    : acesso ASSIGN expr
    ;

// L -> id | L [ E ] | L . id
acesso
    : ID seletor*
    ;

seletor
    : LBRACK expr RBRACK     # seletorIndice
    | DOT ID                 # seletorCampo
    ;

// O 'else' é opcional (como na Tarefa 06). O ANTLR liga cada 'else' ao
// 'if' mais próximo, que é a convenção usual do "else pendente".
condicional
    : IF expr THEN ramo (ELSE ramo)?
    ;

// Um ramo do if não pode ser declaração (a linguagem não cria escopo
// dentro do if).
ramo
    : atribuicao
    | condicional
    | chamada
    | retorno
    ;

// E -> id ( A )      A -> E , A | ε       (livro, seção 6.9)
chamada
    : ID LPAREN argumentos? RPAREN
    ;

argumentos
    : expr (COMMA expr)*
    ;

// S -> return E
retorno
    : RETURN expr
    ;

// ===================== EXPRESSÕES =====================
// Um nível de regra por nível de precedência (da menor para a maior).
// Igualdade e relacionais NÃO são associativos: 'a < b < c' é erro
// sintático, como na Tarefa 06.
expr
    : igualdade
    ;

igualdade
    : relacional (op=(EQ | NE) relacional)?
    ;

relacional
    : aditiva (op=(LT | GT | LE | GE) aditiva)?
    ;

aditiva
    : aditiva op=(PLUS | MINUS) multiplicativa
    | multiplicativa
    ;

multiplicativa
    : multiplicativa op=(TIMES | DIVIDE) unaria
    | unaria
    ;

unaria
    : op=(MINUS | PLUS | NOT) unaria
    | primaria
    ;

primaria
    : LPAREN expr RPAREN     # primParenteses
    | NUM                    # primNum
    | (TRUE | FALSE)         # primBool
    | chamada                # primChamada
    | acesso                 # primAcesso
    ;
