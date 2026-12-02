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

CREATE TABLE IF NOT EXISTS inscricoes