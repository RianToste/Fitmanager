import sqlite3

from database.db import consultar, executar, mensagem_erro
from models.cliente import Cliente

COLUNAS = "id, nome, email, telefone, data_nascimento, data_inscricao"


def criar_cliente(nome, email, telefone, data_nascimento):
    """Insere um cliente e devolve o seu id."""
    try:
        novo_id, _ = executar(
            "INSERT INTO clientes (nome, email, telefone, data_nascimento) VALUES (?, ?, ?, ?)",
            (nome, email, telefone, data_nascimento),
        )
        print(f"[OK] Cliente registado com o ID {novo_id}.")
        return novo_id
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao registar cliente: {mensagem_erro(erro)}")
        return None


def listar_clientes():
    """Devolve todos os clientes ordenados por nome."""
    try:
        linhas = consultar(f"SELECT {COLUNAS} FROM clientes ORDER BY nome")
        return [Cliente.from_row(linha) for linha in linhas]
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao listar clientes: {mensagem_erro(erro)}")
        return []


def pesquisar_clientes(termo):
    """Devolve os clientes pelo nome ou email."""
    try:
        padrao = f"%{termo}%"
        linhas = consultar(
            f"SELECT {COLUNAS} FROM clientes WHERE nome LIKE ? OR email LIKE ? ORDER BY nome",
            (padrao, padrao),
        )
        return [Cliente.from_row(linha) for linha in linhas]
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao pesquisar clientes: {mensagem_erro(erro)}")
        return []


def obter_cliente(cliente_id):
    """Devolve o cliente com o id indicado ou None se não existir."""
    try:
        linhas = consultar(f"SELECT {COLUNAS} FROM clientes WHERE id = ?", (cliente_id,))
        return Cliente.from_row(linhas[0]) if linhas else None
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao consultar cliente: {mensagem_erro(erro)}")
        return None


def atualizar_cliente(cliente_id, nome, email, telefone, data_nascimento):
    """Atualiza os dados de um cliente e indica se a operação teve sucesso."""
    try:
        _, afetadas = executar(
            "UPDATE clientes SET nome = ?, email = ?, telefone = ?, data_nascimento = ? WHERE id = ?",
            (nome, email, telefone, data_nascimento, cliente_id),
        )
        if afetadas == 0:
            print("[ERRO] Cliente não encontrado.")
            return False
        print("[OK] Cliente atualizado com sucesso.")
        return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao atualizar cliente: {mensagem_erro(erro)}")
        return False


def eliminar_cliente(cliente_id):
    """Elimina um cliente (e, em cascata, as suas inscrições e pagamentos)."""
    try:
        _, afetadas = executar("DELETE FROM clientes WHERE id = ?", (cliente_id,))
        if afetadas == 0:
            print("[ERRO] Cliente não encontrado.")
            return False
        print("[OK] Cliente eliminado com sucesso.")
        return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Ao eliminar cliente: {mensagem_erro(erro)}")
        return False
