"""Erro de compilação, comum às três fases de análise."""


class ErroCompilacao(Exception):
    """Interrompe a compilação. 'mensagens' traz as linhas prontas para imprimir,
    no formato 'Erro léxico|sintático|semântico na linha N: ...'."""

    def __init__(self, mensagens):
        super().__init__(mensagens)
        self.mensagens = mensagens
