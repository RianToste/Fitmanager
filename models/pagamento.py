from dataclasses import dataclass

from utils.apresentacao import formatar_euro


@dataclass
class Pagamento:
    """Registo de pagamento de uma mensalidade (estado 'pago' ou 'pendente')."""

    id: int
    inscricao_id: int
    cliente_nome: str
    mes_referencia: str
    valor: float
    data_pagamento: str | None
    estado: str

    CABECALHOS = ("ID", "Cliente", "Mês", "Valor", "Estado", "Data pagamento")

    @classmethod
    def from_row(cls, linha):
        """Cria um Pagamento a partir de uma linha da base de dados."""
        return cls(*linha)

    def como_linha(self):
        """Devolve os campos preparados para apresentação em tabela."""
        return (self.id, self.cliente_nome, self.mes_referencia,
                formatar_euro(self.valor), self.estado, self.data_pagamento or "-")
