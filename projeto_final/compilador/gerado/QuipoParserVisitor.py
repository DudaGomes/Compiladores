# Generated from gramatica/QuipoParser.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .QuipoParser import QuipoParser
else:
    from QuipoParser import QuipoParser

# This class defines a complete generic visitor for a parse tree produced by QuipoParser.

class QuipoParserVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by QuipoParser#programa.
    def visitPrograma(self, ctx:QuipoParser.ProgramaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#item.
    def visitItem(self, ctx:QuipoParser.ItemContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#declTipo.
    def visitDeclTipo(self, ctx:QuipoParser.DeclTipoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#tipoNumerico.
    def visitTipoNumerico(self, ctx:QuipoParser.TipoNumericoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#limiteNum.
    def visitLimiteNum(self, ctx:QuipoParser.LimiteNumContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#declFicha.
    def visitDeclFicha(self, ctx:QuipoParser.DeclFichaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#campo.
    def visitCampo(self, ctx:QuipoParser.CampoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#declReceita.
    def visitDeclReceita(self, ctx:QuipoParser.DeclReceitaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#param.
    def visitParam(self, ctx:QuipoParser.ParamContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#tipoRetorno.
    def visitTipoRetorno(self, ctx:QuipoParser.TipoRetornoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#bloco.
    def visitBloco(self, ctx:QuipoParser.BlocoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#sentenca.
    def visitSentenca(self, ctx:QuipoParser.SentencaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#declaracao.
    def visitDeclaracao(self, ctx:QuipoParser.DeclaracaoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#literal.
    def visitLiteral(self, ctx:QuipoParser.LiteralContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#tipo.
    def visitTipo(self, ctx:QuipoParser.TipoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#limite.
    def visitLimite(self, ctx:QuipoParser.LimiteContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#tipoElem.
    def visitTipoElem(self, ctx:QuipoParser.TipoElemContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#tipoBasico.
    def visitTipoBasico(self, ctx:QuipoParser.TipoBasicoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#atribuicao.
    def visitAtribuicao(self, ctx:QuipoParser.AtribuicaoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#alvo.
    def visitAlvo(self, ctx:QuipoParser.AlvoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#seletor.
    def visitSeletor(self, ctx:QuipoParser.SeletorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#indice.
    def visitIndice(self, ctx:QuipoParser.IndiceContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#condicional.
    def visitCondicional(self, ctx:QuipoParser.CondicionalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#durante.
    def visitDurante(self, ctx:QuipoParser.DuranteContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#conte.
    def visitConte(self, ctx:QuipoParser.ConteContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#interrupcao.
    def visitInterrupcao(self, ctx:QuipoParser.InterrupcaoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#retorno.
    def visitRetorno(self, ctx:QuipoParser.RetornoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#chamada.
    def visitChamada(self, ctx:QuipoParser.ChamadaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#argumento.
    def visitArgumento(self, ctx:QuipoParser.ArgumentoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#expr.
    def visitExpr(self, ctx:QuipoParser.ExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#ou.
    def visitOu(self, ctx:QuipoParser.OuContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#e.
    def visitE(self, ctx:QuipoParser.EContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#nao.
    def visitNao(self, ctx:QuipoParser.NaoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#igualdade.
    def visitIgualdade(self, ctx:QuipoParser.IgualdadeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#relacional.
    def visitRelacional(self, ctx:QuipoParser.RelacionalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#aditiva.
    def visitAditiva(self, ctx:QuipoParser.AditivaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#mult.
    def visitMult(self, ctx:QuipoParser.MultContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#unaria.
    def visitUnaria(self, ctx:QuipoParser.UnariaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#potencia.
    def visitPotencia(self, ctx:QuipoParser.PotenciaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#posfixa.
    def visitPosfixa(self, ctx:QuipoParser.PosfixaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuipoParser#primaria.
    def visitPrimaria(self, ctx:QuipoParser.PrimariaContext):
        return self.visitChildren(ctx)



del QuipoParser