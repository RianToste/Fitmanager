import sqlite3

from database.db import consultar, executar, mensagem_erro
from models.pagamento import Pagamento

SELECT_BASE = """
    SELECT pg.id, pg.inscricao_id, c.nome, pg.mes_referencia, pg.valor,
           pg.data_pagamento, pg.estado
    FROM pagamentos pg
    JOIN inscricoes i ON i.id = pg.inscricao_id
    JOIN clientes c ON c.id = i.cliente_id
"""


def obter_pagamento(pagamento_id):
    """Devolve o pagamento com o id indicado ou None se não existir."""
    try:
        linhas = consultar(SELECT_BASE + " WHERE pg.id = ?", (pagamento_id,))
        return Pagamento.from_row(linhas[0]) if linhas else None
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao consultar pagamento: {mensagem_erro(erro)}")
        return None


def listar_pagamentos(estado=None, mes=None):
    """Devolve os pagamentos, com filtros opcionais por estado e mês."""
    sql, parametros, condicoes = SELECT_BASE, [], []

    if estado:
        condicoes.append("pg.estado = ?")
        parametros.append(estado)
    if mes:
        condicoes.append("pg.mes_referencia = ?")
        parametros.append(mes)
    if condicoes:
        sql += " WHERE " + " AND ".join(condicoes)

    try:
        linhas = consultar(sql + " ORDER BY pg.mes_referencia DESC, c.nome", parametros)
        return [Pagamento.from_row(linha) for linha in linhas]
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao listar pagamentos: {mensagem_erro(erro)}")
        return []


def registar_pagamento(pagamento_id, data_pagamento):
    """Marca uma mensalidade pendente como paga na data indicada."""
    pagamento = obter_pagamento(pagamento_id)
    if pagamento is None:
        print("[ERRO] Mensalidade não encontrada.")
        return False
    if pagamento.estado == "pago":
        print("[ERRO] Esta mensalidade já se encontra paga.")
        return False

    try:
        executar(
            "UPDATE pagamentos SET estado = 'pago', data_pagamento = ? WHERE id = ?",
            (data_pagamento, pagamento_id),
        )
        print(f"[OK] Pagamento de {pagamento.valor:.2f} € registado com sucesso.")
        return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao registar pagamento: {mensagem_erro(erro)}")
        return False


def anular_pagamento(pagamento_id):
    """Repõe um pagamento como pendente (correção de um registo errado)."""
    pagamento = obter_pagamento(pagamento_id)
    if pagamento is None:
        print("[ERRO] Pagamento não encontrado.")
        return False
    if pagamento.estado != "pago":
        print("[ERRO] Só é possível anular pagamentos já efetuados.")
        return False

    try:
        executar(
            "UPDATE pagamentos SET estado = 'pendente', data_pagamento = NULL WHERE id = ?",
            (pagamento_id,),
        )
        print("[OK] Pagamento anulado; a mensalidade voltou a pendente.")
        return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao anular pagamento: {mensagem_erro(erro)}")
        return False
