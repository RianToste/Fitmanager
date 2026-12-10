from dataclasses import dataclass


@dataclass
class Cliente:
    """Cliente do ginásio (uma linha da tabela clientes)."""

    id: int
    nome: str
    email: str
    telefone: str | None
    data_nascimento: str | None
    data_inscricao: str

    CABECALHOS = ("ID", "Nome", "Email", "Telefone", "Nascimento", "Inscrição")

    @classmethod
    def from_row(cls, linha):
        """Cria um Cliente a partir de uma linha devolvida pela base de dados."""
        return cls(*linha)

    def como_linha(self):
        """Devolve os campos preparados para apresentação em tabela."""
        return (self.id, self.nome, self.email, self.telefone or "-",
                self.data_nascimento or "-", self.data_inscricao)
