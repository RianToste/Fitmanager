# Fitmanager

Sistema de gestão de ginásio em Python, com interface em linha de comandos e base de dados SQLite.

## 1. Identificação do projeto

| | |
|---|---|
| **Projeto** | Fitmanager |
| **Módulo** | 15 – Especificação, Desenvolvimento, Testes e Documentação |
| **Autores** | Rian Toste e Fábio Ferreira |
| **Turma** | [indicar turma] |
| **Versão** | 1.0.0 |
| **Repositório** | https://github.com/RianToste/Fitmanager |

## 2. Descrição e objetivo

Os ginásios de pequena dimensão controlam frequentemente clientes e mensalidades em papel ou folhas de cálculo, o que dificulta saber quem está inscrito, em que plano e quem tem pagamentos em atraso.

O Fitmanager centraliza esta gestão. Permite:

- registar e gerir **clientes**;
- definir **planos** com preço mensal;
- **inscrever** clientes nos planos;
- gerar as **mensalidades** de cada mês e registar os **pagamentos**;
- consultar **relatórios** (receita, balanço mensal e atrasos).

**Público-alvo:** rececionistas e administradores de ginásios.

**Dados guardados:** clientes, planos, inscrições e pagamentos (ver secção 7).

## 3. Requisitos para executar

- Python 3.10 ou superior.
- Nenhuma biblioteca externa (usa apenas `sqlite3`, `re`, `datetime` e `dataclasses`, incluídos no Python).

## 4. Instalação e execução

```bash
git clone https://github.com/RianToste/Fitmanager.git
cd Fitmanager
python main.py          # no Windows também: py main.py
```

A base de dados `database/fitmanager.db` é criada automaticamente no primeiro arranque, se não existir.

Comandos úteis (executar na pasta do projeto):

| Objetivo | Comando |
|----------|---------|
| Carregar dados de exemplo numa base vazia | `python -m database.dados_exemplo` |
| Executar os testes automáticos | `python -m unittest discover -s tests -t .` |
| Começar do zero | apagar `database/fitmanager.db` e voltar a executar `main.py` |

## 5. Manual de utilização

Ao iniciar, aparece o menu principal. Escreve o número da opção e prime Enter; a opção `0` volta atrás ou sai.

```
1 - Clientes        2 - Planos        3 - Inscrições
4 - Mensalidades e pagamentos         5 - Relatórios         0 - Sair
```

| Menu | Opções |
|------|--------|
| **Clientes** | Inserir, listar, pesquisar (nome ou email), alterar, eliminar |
| **Planos** | Inserir, listar, alterar, eliminar |
| **Inscrições** | Inscrever cliente num plano, listar todas/ativas, alterar plano, terminar, eliminar |
| **Mensalidades e pagamentos** | Gerar mensalidades do mês, listar pendentes, registar pagamento, anular pagamento, listar pagamentos, eliminar mensalidade pendente |
| **Relatórios** | Resumo geral, balanço mensal, mensalidades em atraso, receita por plano |

Regras de utilização:

- Datas no formato `AAAA-MM-DD` (ex.: `2026-12-31`) e meses no formato `AAAA-MM` (ex.: `2026-12`).
- Entre parênteses retos aparece o valor por omissão (ou o valor atual, ao alterar): **Enter** aceita-o.
- Campos marcados como "(opcional)" podem ficar em branco.
- Se um dado for inválido, o programa explica o erro e volta a pedi-lo.
- Operações destrutivas pedem confirmação (`s`/`n`).
- Fluxo normal de um mês: criar cliente → criar plano → inscrever o cliente → gerar mensalidades do mês → registar pagamentos → consultar relatórios.

## 6. Principais ficheiros e funções

```
Fitmanager/
├── main.py                       # ponto de entrada
├── database/
│   ├── db.py                     # ligação, criação de tabelas e funções de acesso
│   ├── dados_exemplo.py          # dados de demonstração
│   └── fitmanager.db             # base de dados SQLite
├── models/                       # classes que representam as entidades
├── services/                     # regras de negócio e instruções SQL
├── menus/                        # interação com o utilizador
├── utils/                        # validação de dados e apresentação
├── tests/test_fitmanager.py      # testes automáticos
└── docs/                         # requisitos, casos de uso, testes e evidências
```

| Ficheiro | Funções / classes principais |
|----------|------------------------------|
| `database/db.py` | `get_connection` (abre a ligação com `PRAGMA foreign_keys = ON`), `criar_tabelas`, `executar` (INSERT/UPDATE/DELETE numa transação), `consultar` (SELECT), `mensagem_erro` (traduz erros do SQLite) |
| `models/` | `Cliente`, `Plano`, `Inscricao`, `Mensalidade`, `Pagamento`: dataclasses com `from_row` e `como_linha` |
| `services/cliente_service.py` | `criar_cliente`, `listar_clientes`, `pesquisar_clientes`, `obter_cliente`, `atualizar_cliente`, `eliminar_cliente` |
| `services/plano_service.py` | `criar_plano`, `listar_planos`, `obter_plano`, `atualizar_plano`, `eliminar_plano` |
| `services/inscricao_service.py` | `criar_inscricao`, `listar_inscricoes`, `obter_inscricao`, `alterar_plano`, `terminar_inscricao`, `eliminar_inscricao` |
| `services/mensalidade_service.py` | `gerar_mensalidades`, `listar_pendentes`, `eliminar_mensalidade` |
| `services/pagamento_service.py` | `registar_pagamento`, `anular_pagamento`, `listar_pagamentos`, `obter_pagamento` |
| `services/relatorio_service.py` | `resumo_geral`, `resumo_mensal`, `mensalidades_em_atraso`, `receita_por_plano` |
| `menus/` | Um ficheiro por menu; cada opção é uma função que pede dados, chama o serviço e mostra o resultado |
| `utils/validacoes.py` | `validar_nome`, `validar_email`, `validar_telefone`, `validar_data`, `validar_data_nascimento`, `validar_mes`, `validar_preco`, `validar_id`; `pedir` (repete até o dado ser válido) e `confirmar` |
| `utils/apresentacao.py` | `executar_menu` (ciclo de qualquer menu), `imprimir_tabela`, `formatar_euro`, `titulo` |

**Conceitos de programação usados:** variáveis e constantes (`DB_PATH`, `PADRAO_EMAIL`), condições (`if`/`elif` nas regras e validações), ciclos (`while True` em `pedir` e `executar_menu`; `for` ao percorrer registos), funções por responsabilidade, classes (`dataclass`) e tratamento de exceções (`try/except/finally`).

## 7. Estrutura da base de dados

Motor: SQLite (ficheiro `database/fitmanager.db`).

```mermaid
erDiagram
    clientes ||--o{ inscricoes : "tem"
    planos   ||--o{ inscricoes : "define"
    inscricoes ||--o{ pagamentos : "gera"
```

**clientes**: `id` (PK), `nome` (obrigatório), `email` (obrigatório, único), `telefone`, `data_nascimento`, `data_inscricao` (por omissão, hoje).

**planos**: `id` (PK), `nome` (obrigatório, único), `preco_mensal` (obrigatório), `descricao`.

**inscricoes**: `id` (PK), `cliente_id` (FK → clientes, `ON DELETE CASCADE`), `plano_id` (FK → planos, `ON DELETE RESTRICT`), `data_inicio`, `data_fim`, `ativa` (1 = ativa, 0 = terminada).

**pagamentos** (cada linha é uma mensalidade): `id` (PK), `inscricao_id` (FK → inscricoes, `ON DELETE CASCADE`), `mes_referencia` (`AAAA-MM`), `valor`, `data_pagamento`, `estado` (`pendente` ou `pago`, com `CHECK`). Restrição `UNIQUE (inscricao_id, mes_referencia)`.

Operações principais: `INSERT` (registos novos), `SELECT` com `JOIN` e `LIKE` (consultas e pesquisa), `UPDATE` (alterações, pagamentos, fim de inscrição), `DELETE` (eliminações), `INSERT OR IGNORE ... SELECT` (geração de mensalidades) e `GROUP BY` (relatórios). Todos os valores são passados com parâmetros `?`, o que evita SQL injection.

## 8. Exemplos de utilização

**Registar um cliente**
```
Opção: 1  → 1
Nome: Ana Silva
Email: ana.silva@exemplo.pt
Telefone (opcional): 912345678
Data de nascimento AAAA-MM-DD (opcional): 1995-05-20
[OK] Cliente registado com o ID 1.
```

**Tratamento de erro**
```
Email: ana-invalido
[ERRO] Email inválido. Exemplo: nome@dominio.pt
Email:
```

**Gerar mensalidades e registar um pagamento**
```
Mês AAAA-MM [2026-12]:
[OK] 3 mensalidade(s) gerada(s) para 2026-12.
ID da mensalidade: 3
Data do pagamento AAAA-MM-DD [2026-12-09]:
[OK] Pagamento de 29.90 € registado com sucesso.
```

**Relatório de mensalidades em atraso**
```
Cliente      Telefone   Mês      Valor
-----------  ---------  -------  -------
Bruno Costa  965432109  2026-11  21.90 €
Valor total em atraso: 21.90 €
```

Sessões completas, com todos os casos de sucesso e de erro, estão em `docs/evidencias/`.

## 9. Problemas encontrados e soluções

| Problema | Solução |
|----------|---------|
| O projeto começou planeado para MySQL (exigia servidor e `config.py` com credenciais). | Passou a usar SQLite, sem servidor nem instalação. O esquema ficou em `db.py` (`criar_tabelas`). |
| No SQLite as chaves estrangeiras vêm desativadas, pelo que `ON DELETE CASCADE` e `RESTRICT` não funcionavam. | `PRAGMA foreign_keys = ON` em cada ligação (`get_connection`). |
| `criar_tabelas()` era chamada ao importar `db.py`, alterando a base de dados real até durante os testes. | A chamada passou para `main.py`; os testes usam uma base de dados temporária. |
| Gerar mensalidades duas vezes duplicava cobranças. | `UNIQUE (inscricao_id, mes_referencia)` e `INSERT OR IGNORE`; repetir o mês cria 0 registos. |
| Os números (IDs) das mensalidades saltavam após tentativas ignoradas. | Comportamento normal do `AUTOINCREMENT` no SQLite; os IDs são identificadores e não contadores. |
| A "receita por plano" somava o preço de planos sem inscrições (efeito do `LEFT JOIN`). | Receita calculada como `COUNT(inscrições) * preço`, ficando 0 nesses casos. |
| Datas e valores inválidos chegavam à base de dados. | Funções `validar_*` com `ValueError` e a função `pedir`, que repete a pergunta até o dado ser válido. |
| Mensagens técnicas do SQLite (ex.: `UNIQUE constraint failed`) confundiam o utilizador. | `mensagem_erro` traduz os erros mais comuns para mensagens claras. |
