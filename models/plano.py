from dataclasses import dataclass

from utils.apresentacao import formatar_euro


@dataclass
class Plano:
    """Plano de subscrição do ginásio (uma linha da tabela planos)."""

    id: int
    nome: str
    preco_mensal: float
    descricao: str | None

    CABECALHOS = ("ID", "Plano", "Preço mensal", "Descrição")

    @classmethod
    def from_row(cls, linha):
        """Cria um Plano a partir de uma linha da base de dados."""
        return cls(*linha)

    def como_linha(self):
        """Devolve os campos preparados para apresentação em tabela."""
        return (self.id, self.nome, formatar_euro(self.preco_mensal), self.descricao or "-")
