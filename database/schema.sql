CREATE DATABASE IF NOT EXISTS fitmanager (
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;
);

USE fitmanager;

CREATE TABLE IF NOT EXISTS clientes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    telefone VARCHAR(20),
    data_nascimento DATE,
    data_inscricao DATE NOT NULL DEFAULT (CURRENT_DATE)
);

CREATE TABLE IF NOT EXISTS planos(
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(50), NOT NULL UNIQUE,
    preco_mensal DECIMAL(8, 2) NOT NULL,
    descricao VARCHAR(300)    
);

CREATE TABLE IF NOT EXISTS inscricoes(
    id           INT  AUTO_INCREMENT PRIMARY KEY,
    cliente_id   INT  NOT NULL,
    plano_id     INT  NOT NULL,
    data_inicio DATE NOT NULL DEFAULT (CURRENT_DATE),
    data_fim DATE,
    ativa TINYINT(1) NOT NULL DEFAULT 1,

    FOREIGN KEY (cliente_id) REFERENCES clientes(id) ON DELETE CASCADE,
    FOREIGN KEY (plano_id)   REFERENCES planos(id)   ON DELETE RESTRICT
);

CREATE TABLE IF NOT EXISTS pagamentos (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    inscricao_id    INT           NOT NULL,
    mes_referencia  VARCHAR(7)    NOT NULL,
    valor           DECIMAL(8, 2) NOT NULL,
    data_pagamento  DATE,
    estado          ENUM('pago', 'pendente') NOT NULL DEFAULT 'pendente',

    UNIQUE KEY uq_inscricao_mes (inscricao_id, mes_referencia),

    FOREIGN KEY (inscricao_id) REFERENCES inscricoes(id) ON DELETE CASCADE
);

INSERT IGNORE INTO planos (nome, preco_mensal, descricao) VALUES
    ('Básico', 25,00, 'Pode treinar diariamente na sala de musculação'),
    ('Standard', 40,00, 'Musculação + Treinos em grupo'),
    ('Premium', 50,00, 'Acesso total + Personal trainer + Sauna diariamente');
