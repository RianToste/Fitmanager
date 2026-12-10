import sqlite3

from database.db import consultar, executar, mensagem_erro
from models.plano import Plano

COLUNAS = "id, nome, preco_mensal, descricao"


def criar_plano(nome, preco_mensal, descricao):
    """Insere um plano e devolve o seu id (None se ocorrer erro)."""
    try:
        novo_id, _ = executar(
            "INSERT INTO planos (nome, preco_mensal, descricao) VALUES (?, ?, ?)",
            (nome, preco_mensal, descricao),
        )
        print(f"[OK] Plano registado com o ID {novo_id}.")
        return novo_id
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao registar plano: {mensagem_erro(erro)}")
        return None


def listar_planos():
    """Devolve todos os planos ordenados por preço."""
    try:
        linhas = consultar(f"SELECT {COLUNAS} FROM planos ORDER BY preco_mensal")
        return [Plano.from_row(linha) for linha in linhas]
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao listar planos: {mensagem_erro(erro)}")
        return []


def obter_plano(plano_id):
    """Devolve o plano com o id indicado ou None se não existir."""
    try:
        linhas = consultar(f"SELECT {COLUNAS} FROM planos WHERE id = ?", (plano_id,))
        return Plano.from_row(linhas[0]) if linhas else None
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao consultar plano: {mensagem_erro(erro)}")
        return None


def atualizar_plano(plano_id, nome, preco_mensal, descricao):
    """Atualiza um plano; as mensalidades já geradas mantêm o valor antigo."""
    try:
        _, afetadas = executar(
            "UPDATE planos SET nome = ?, preco_mensal = ?, descricao = ? WHERE id = ?",
            (nome, preco_mensal, descricao, plano_id),
        )
        if afetadas == 0:
            print("[ERRO] Plano não encontrado.")
            return False
        print("[OK] Plano atualizado com sucesso.")
        return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao atualizar plano: {mensagem_erro(erro)}")
        return False


def eliminar_plano(plano_id):
    """Elimina um plano; a base de dados impede-o se existirem inscrições."""
    try:
        _, afetadas = executar("DELETE FROM planos WHERE id = ?", (plano_id,))
        if afetadas == 0:
            print("[ERRO] Plano não encontrado.")
            return False
        print("[OK] Plano eliminado com sucesso.")
        return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Não foi possível eliminar o plano: {mensagem_erro(erro)}")
        return False
