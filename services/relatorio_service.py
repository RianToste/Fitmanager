import sqlite3

from database.db import consultar, mensagem_erro


def resumo_geral():
    """Devolve (clientes, planos, inscrições ativas, receita mensal prevista)."""
    try:
        clientes = consultar("SELECT COUNT(*) FROM clientes")[0][0]
        planos = consultar("SELECT COUNT(*) FROM planos")[0][0]
        ativas, receita = consultar(
            """
            SELECT COUNT(*), COALESCE(SUM(p.preco_mensal), 0)
            FROM inscricoes i JOIN planos p ON p.id = i.plano_id
            WHERE i.ativa = 1
            """
        )[0]
        return clientes, planos, ativas, receita
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao gerar resumo geral: {mensagem_erro(erro)}")
        return None


def resumo_mensal(mes):
    """Devolve (nº pagas, total pago, nº pendentes, total pendente) de um mês."""
    try:
        linhas = consultar(
            """
            SELECT estado, COUNT(*), COALESCE(SUM(valor), 0)
            FROM pagamentos WHERE mes_referencia = ? GROUP BY estado
            """,
            (mes,),
        )
        dados = {estado: (total, soma) for estado, total, soma in linhas}
        pagas, total_pago = dados.get("pago", (0, 0))
        pendentes, total_pendente = dados.get("pendente", (0, 0))
        return pagas, total_pago, pendentes, total_pendente
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao gerar resumo mensal: {mensagem_erro(erro)}")
        return None


def mensalidades_em_atraso(mes_atual):
    """Devolve (cliente, telefone, mês, valor) das mensalidades pendentes de meses anteriores."""
    try:
        return consultar(
            """
            SELECT c.nome, COALESCE(c.telefone, '-'), pg.mes_referencia, pg.valor
            FROM pagamentos pg
            JOIN inscricoes i ON i.id = pg.inscricao_id
            JOIN clientes c ON c.id = i.cliente_id
            WHERE pg.estado = 'pendente' AND pg.mes_referencia < ?
            ORDER BY pg.mes_referencia, c.nome
            """,
            (mes_atual,),
        )
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao listar mensalidades em atraso: {mensagem_erro(erro)}")
        return []


def receita_por_plano():
    """Devolve (plano, inscrições ativas, receita mensal prevista) por plano."""
    try:
        return consultar(
            """
            SELECT p.nome, COUNT(i.id), COUNT(i.id) * p.preco_mensal
            FROM planos p
            LEFT JOIN inscricoes i ON i.plano_id = p.id AND i.ativa = 1
            GROUP BY p.id
            ORDER BY p.preco_mensal
            """
        )
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao gerar receita por plano: {mensagem_erro(erro)}")
        return []
