from dataclasses import dataclass

from utils.apresentacao import formatar_euro


@dataclass
class Mensalidade:
    """Valor a cobrar a um cliente num determinado mês (ainda por pagar)."""

    id: int
    inscricao_id: int
    cliente_nome: str
    plano_nome: str
    mes_referencia: str
    valor: float

    CABECALHOS = ("ID", "Cliente", "Plano", "Mês", "Valor")

    @classmethod
    def from_row(cls, linha):
        """Cria uma Mensalidade a partir de uma linha da base de dados."""
        return cls(*linha)

    def como_linha(self):
        """Devolve os campos preparados para apresentação em tabela."""
        return (self.id, self.cliente_nome, self.plano_nome,
                self.mes_referencia, formatar_euro(self.valor))
