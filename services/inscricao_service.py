import sqlite3

from database.db import consultar, executar, mensagem_erro
from models.inscricao import Inscricao
from services.cliente_service import obter_cliente
from services.plano_service import obter_plano

SELECT_BASE = """
    SELECT i.id, i.cliente_id, i.plano_id, i.data_inicio, i.data_fim, i.ativa, c.nome, p.nome
    FROM inscricoes i
    JOIN clientes c ON c.id = i.cliente_id
    JOIN planos p ON p.id = i.plano_id
"""


def obter_inscricao(inscricao_id):
    """Devolve a inscrição com o id indicado ou None se não existir."""
    try:
        linhas = consultar(SELECT_BASE + " WHERE i.id = ?", (inscricao_id,))
        return Inscricao.from_row(linhas[0]) if linhas else None
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao consultar inscrição: {mensagem_erro(erro)}")
        return None


def listar_inscricoes(apenas_ativas=False):
    """Devolve as inscrições, opcionalmente só as ativas."""
    try:
        filtro = " WHERE i.ativa = 1" if apenas_ativas else ""
        linhas = consultar(SELECT_BASE + filtro + " ORDER BY c.nome, i.data_inicio")
        return [Inscricao.from_row(linha) for linha in linhas]
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao listar inscrições: {mensagem_erro(erro)}")
        return []


def criar_inscricao(cliente_id, plano_id, data_inicio):
    """Inscreve um cliente num plano; cada cliente só pode ter uma inscrição ativa."""
    if obter_cliente(cliente_id) is None:
        print("[ERRO] Cliente não encontrado.")
        return None
    if obter_plano(plano_id) is None:
        print("[ERRO] Plano não encontrado.")
        return None

    try:
        ativas = consultar(
            "SELECT COUNT(*) FROM inscricoes WHERE cliente_id = ? AND ativa = 1", (cliente_id,)
        )[0][0]
        if ativas > 0:
            print("[ERRO] O cliente já tem uma inscrição ativa. Termine-a antes de criar outra.")
            return None

        novo_id, _ = executar(
            "INSERT INTO inscricoes (cliente_id, plano_id, data_inicio) VALUES (?, ?, ?)",
            (cliente_id, plano_id, data_inicio),
        )
        print(f"[OK] Inscrição registada com o ID {novo_id}.")
        return novo_id
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao registar inscrição: {mensagem_erro(erro)}")
        return None


def alterar_plano(inscricao_id, novo_plano_id):
    """Muda o plano de uma inscrição ativa (afeta apenas mensalidades futuras)."""
    inscricao = obter_inscricao(inscricao_id)
    if inscricao is None:
        print("[ERRO] Inscrição não encontrada.")
        return False
    if not inscricao.ativa:
        print("[ERRO] Só é possível alterar o plano de inscrições ativas.")
        return False
    if obter_plano(novo_plano_id) is None:
        print("[ERRO] Plano não encontrado.")
        return False

    try:
        executar("UPDATE inscricoes SET plano_id = ? WHERE id = ?", (novo_plano_id, inscricao_id))
        print("[OK] Plano da inscrição alterado com sucesso.")
        return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao alterar plano: {mensagem_erro(erro)}")
        return False


def terminar_inscricao(inscricao_id, data_fim):
    """Termina uma inscrição ativa, guardando a data de fim."""
    inscricao = obter_inscricao(inscricao_id)
    if inscricao is None:
        print("[ERRO] Inscrição não encontrada.")
        return False
    if not inscricao.ativa:
        print("[ERRO] A inscrição já se encontra terminada.")
        return False
    if data_fim < inscricao.data_inicio:
        print("[ERRO] A data de fim não pode ser anterior à data de início.")
        return False

    try:
        executar("UPDATE inscricoes SET ativa = 0, data_fim = ? WHERE id = ?", (data_fim, inscricao_id))
        print("[OK] Inscrição terminada com sucesso.")
        return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao terminar inscrição: {mensagem_erro(erro)}")
        return False


def eliminar_inscricao(inscricao_id):
    """Elimina uma inscrição e, em cascata, os pagamentos associados."""
    try:
        _, afetadas = executar("DELETE FROM inscricoes WHERE id = ?", (inscricao_id,))
        if afetadas == 0:
            print("[ERRO] Inscrição não encontrada.")
            return False
        print("[OK] Inscrição eliminada com sucesso.")
        return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao eliminar inscrição: {mensagem_erro(erro)}")
        return False
