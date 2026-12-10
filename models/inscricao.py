from dataclasses import dataclass


@dataclass
class Inscricao:
    """Ligação de um cliente a um plano, com os nomes obtidos por JOIN."""

    id: int
    cliente_id: int
    plano_id: int
    data_inicio: str
    data_fim: str | None
    ativa: int
    cliente_nome: str = ""
    plano_nome: str = ""

    CABECALHOS = ("ID", "Cliente", "Plano", "Início", "Fim", "Estado")

    @classmethod
    def from_row(cls, linha):
        """Cria uma Inscricao a partir de uma linha da base de dados."""
        return cls(*linha)

    def como_linha(self):
        """Devolve os campos preparados para apresentação em tabela."""
        estado = "ativa" if self.ativa else "terminada"
        return (self.id, self.cliente_nome, self.plano_nome,
                self.data_inicio, self.data_fim or "-", estado)
