import sqlite3
from pathlib import Path


DB_PATH = Path(__file__).resolve().parent / "fitmanager.db"


def get_connection():
    """Abre a ligação ao SQLite com as chaves estrangeiras ativas."""
    try:
        connection = sqlite3.connect(DB_PATH)

        # Ativar as foreign_keys
        connection.execute("PRAGMA foreign_keys = ON")

        return connection

    except sqlite3.Error as erro:
        print(f"[ERRO] Ligação à base de dados: {erro}")
        return None


def criar_tabelas():
    """Cria as tabelas da aplicação caso ainda não existam."""
    connection = get_connection()

    if connection is None:
        return

    try:
        with connection:

            # Tabela de clientes
            connection.execute("""
                CREATE TABLE IF NOT EXISTS clientes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome VARCHAR(100) NOT NULL,
                    email VARCHAR(150) NOT NULL UNIQUE,
                    telefone VARCHAR(20),
                    data_nascimento DATE,
                    data_inscricao DATE NOT NULL DEFAULT (DATE('now'))
                )
            """)

            # Tabela de planos
            connection.execute("""
                CREATE TABLE IF NOT EXISTS planos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome VARCHAR(50)   NOT NULL UNIQUE,
                    preco_mensal DECIMAL(8, 2) NOT NULL,
                    descricao VARCHAR(255)
                )
            """)

            # Tabela de inscrições
            connection.execute("""
                CREATE TABLE IF NOT EXISTS inscricoes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    cliente_id INTEGER NOT NULL,
                    plano_id INTEGER NOT NULL,
                    data_inicio DATE NOT NULL DEFAULT (DATE('now')),
                    data_fim DATE,
                    ativa TINYINT(1) NOT NULL DEFAULT 1,

                    FOREIGN KEY (cliente_id)
                        REFERENCES clientes(id)
                        ON DELETE CASCADE,

                    FOREIGN KEY (plano_id)
                        REFERENCES planos(id)
                        ON DELETE RESTRICT
                )
            """)

            # Tabela de pagamentos
            connection.execute("""
                CREATE TABLE IF NOT EXISTS pagamentos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    inscricao_id INTEGER NOT NULL,
                    mes_referencia  VARCHAR(7) NOT NULL,
                    valor DECIMAL(8, 2) NOT NULL,
                    data_pagamento DATE,
                    estado TEXT NOT NULL DEFAULT 'pendente',

                    UNIQUE (inscricao_id, mes_referencia),

                    CHECK (estado IN ('pago', 'pendente')),

                    FOREIGN KEY (inscricao_id)
                        REFERENCES inscricoes(id)
                        ON DELETE CASCADE
                )
            """)

    except sqlite3.Error as erro:
        print(f"[ERRO] Ao criar tabelas: {erro}")

    finally:
        connection.close()


MENSAGENS_DUPLICADO = {
    "clientes.email": "Já existe um cliente com esse email.",
    "planos.nome": "Já existe um plano com esse nome.",
    "pagamentos.inscricao_id": "Essa mensalidade já existe para a inscrição indicada.",
}


def executar(sql, parametros=()):
    """Executa INSERT/UPDATE/DELETE numa transação e devolve (último id, linhas afetadas)."""
    connection = get_connection()

    if connection is None:
        raise sqlite3.Error("sem ligação à base de dados")

    try:
        with connection:
            cursor = connection.execute(sql, parametros)
            return cursor.lastrowid, cursor.rowcount
    finally:
        connection.close()


def consultar(sql, parametros=()):
    """Executa um SELECT e devolve a lista de linhas (tuplos)."""
    connection = get_connection()

    if connection is None:
        raise sqlite3.Error("sem ligação à base de dados")

    try:
        return connection.execute(sql, parametros).fetchall()
    finally:
        connection.close()


def mensagem_erro(erro):
    """Traduz um erro do SQLite para uma mensagem percetível pelo utilizador."""
    texto = str(erro)

    if isinstance(erro, sqlite3.IntegrityError):
        for campo, mensagem in MENSAGENS_DUPLICADO.items():
            if campo in texto:
                return mensagem
        if "FOREIGN KEY" in texto:
            return "Operação não permitida: existem registos associados."

    return texto
