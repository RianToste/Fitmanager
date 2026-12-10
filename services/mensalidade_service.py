import sqlite3

from database.db import consultar, executar, mensagem_erro
from models.mensalidade import Mensalidade

SELECT_PENDENTES = """
    SELECT pg.id, pg.inscricao_id, c.nome, p.nome, pg.mes_referencia, pg.valor
    FROM pagamentos pg
    JOIN inscricoes i ON i.id = pg.inscricao_id
    JOIN clientes c ON c.id = i.cliente_id
    JOIN planos p ON p.id = i.plano_id
    WHERE pg.estado = 'pendente'
"""


def gerar_mensalidades(mes):
    """Cria a mensalidade pendente do mês para cada inscrição ativa; devolve quantas criou."""
    try:
        _, criadas = executar(
            """
            INSERT OR IGNORE INTO pagamentos (inscricao_id, mes_referencia, valor)
            SELECT i.id, ?, p.preco_mensal
            FROM inscricoes i
            JOIN planos p ON p.id = i.plano_id
            WHERE i.ativa = 1 AND substr(i.data_inicio, 1, 7) <= ?
            """,
            (mes, mes),
        )
        print(f"[OK] {criadas} mensalidade(s) gerada(s) para {mes}.")
        return criadas
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao gerar mensalidades: {mensagem_erro(erro)}")
        return None


def listar_pendentes(mes=None, cliente_id=None):
    """Devolve as mensalidades por pagar, com filtros opcionais por mês e cliente."""
    sql, parametros = SELECT_PENDENTES, []

    if mes:
        sql += " AND pg.mes_referencia = ?"
        parametros.append(mes)
    if cliente_id:
        sql += " AND i.cliente_id = ?"
        parametros.append(cliente_id)

    try:
        linhas = consultar(sql + " ORDER BY pg.mes_referencia, c.nome", parametros)
        return [Mensalidade.from_row(linha) for linha in linhas]
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao listar mensalidades: {mensagem_erro(erro)}")
        return []


def eliminar_mensalidade(mensalidade_id):
    """Elimina uma mensalidade pendente (as já pagas não podem ser eliminadas)."""
    try:
        _, afetadas = executar(
            "DELETE FROM pagamentos WHERE id = ? AND estado = 'pendente'", (mensalidade_id,)
        )
        if afetadas == 0:
            print("[ERRO] Mensalidade pendente não encontrada (as pagas não podem ser eliminadas).")
            return False
        print("[OK] Mensalidade eliminada com sucesso.")
        return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao eliminar mensalidade: {mensagem_erro(erro)}")
        return False
