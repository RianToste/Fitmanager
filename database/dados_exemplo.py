import contextlib
import io
from datetime import date

from database.db import consultar, criar_tabelas
from services import (cliente_service, inscricao_service, mensalidade_service,
                      pagamento_service, plano_service)


def mes_anterior(data, atras):
    """Devolve o mês (AAAA-MM) situado 'atras' meses antes da data."""
    indice = data.year * 12 + data.month - 1 - atras
    return f"{indice // 12}-{indice % 12 + 1:02d}"


def popular():
    """Insere planos, clientes, inscrições e mensalidades de exemplo numa base vazia."""
    criar_tabelas()
    if consultar("SELECT COUNT(*) FROM clientes")[0][0] > 0:
        print("A base de dados já tem dados; nada foi inserido.")
        return

    hoje = date.today()
    inicio = f"{mes_anterior(hoje, 3)}-05"

    planos = [("Básico", 19.90, "Acesso à sala de musculação"),
              ("Standard", 29.90, "Musculação e aulas de grupo"),
              ("Premium", 44.90, "Acesso total e treino personalizado")]
    clientes = [("Ana Silva", "ana.silva@exemplo.pt", "912345678", "1995-05-20"),
                ("Bruno Costa", "bruno.costa@exemplo.pt", "923456789", "1988-11-02"),
                ("Carla Mendes", "carla.mendes@exemplo.pt", None, "2001-03-14"),
                ("Daniel Rocha", "daniel.rocha@exemplo.pt", "934567890", "1992-08-30"),
                ("Eva Martins", "eva.martins@exemplo.pt", "965432109", None)]

    with contextlib.redirect_stdout(io.StringIO()):
        ids_planos = [plano_service.criar_plano(*plano) for plano in planos]
        ids_clientes = [cliente_service.criar_cliente(*cliente) for cliente in clientes]

        for cliente_id, plano_id in zip(ids_clientes[:4], [ids_planos[1], ids_planos[0],
                                                           ids_planos[2], ids_planos[1]]):
            inscricao_service.criar_inscricao(cliente_id, plano_id, inicio)

        for atras in (2, 1, 0):
            mensalidade_service.gerar_mensalidades(mes_anterior(hoje, atras))

        for pagamento in pagamento_service.listar_pagamentos():
            em_atraso = pagamento.cliente_nome == "Bruno Costa" and pagamento.mes_referencia < mes_anterior(hoje, 0)
            pendente_atual = pagamento.mes_referencia == mes_anterior(hoje, 0) and pagamento.cliente_nome != "Ana Silva"
            if not em_atraso and not pendente_atual:
                pagamento_service.registar_pagamento(pagamento.id, f"{pagamento.mes_referencia}-08")

    print("Dados de exemplo inseridos com sucesso.")


if __name__ == "__main__":
    popular()
