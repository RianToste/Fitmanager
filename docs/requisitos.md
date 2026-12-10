# Requisitos – Fitmanager

## 1. Requisitos funcionais

| ID | Requisito | Menu |
|----|-----------|------|
| RF01 | Inserir, listar, pesquisar (nome/email), alterar e eliminar clientes. | Clientes |
| RF02 | Inserir, listar, alterar e eliminar planos de subscrição. | Planos |
| RF03 | Inscrever um cliente num plano, listar inscrições (todas/ativas), alterar o plano, terminar e eliminar inscrições. | Inscrições |
| RF04 | Gerar as mensalidades de um mês para todas as inscrições ativas. | Mensalidades e pagamentos |
| RF05 | Registar o pagamento de uma mensalidade e anular um pagamento registado por engano. | Mensalidades e pagamentos |
| RF06 | Listar mensalidades pendentes e pagamentos, com filtros por estado e mês; eliminar mensalidades pendentes. | Mensalidades e pagamentos |
| RF07 | Apresentar relatórios: resumo geral, balanço mensal, mensalidades em atraso e receita por plano. | Relatórios |
| RF08 | Validar todos os dados introduzidos antes de os guardar. | Transversal |
| RF09 | Guardar os dados de forma persistente numa base de dados SQLite. | Transversal |
| RF10 | Mostrar mensagens `[OK]` e `[ERRO]` em todas as operações. | Transversal |

## 2. Regras de negócio

| ID | Regra |
|----|-------|
| RN01 | O email de cada cliente é único. |
| RN02 | O nome de cada plano é único e o preço mensal é superior a 0. |
| RN03 | Um cliente só pode ter uma inscrição ativa em simultâneo. |
| RN04 | Um plano com inscrições associadas não pode ser eliminado (`ON DELETE RESTRICT`). |
| RN05 | Eliminar um cliente elimina também as suas inscrições e pagamentos (`ON DELETE CASCADE`), após confirmação. |
| RN06 | Existe no máximo uma mensalidade por inscrição e mês (`UNIQUE (inscricao_id, mes_referencia)`). |
| RN07 | Só inscrições ativas, iniciadas até ao mês indicado, geram mensalidades. |
| RN08 | O valor da mensalidade é o preço do plano no momento da geração; alterações posteriores ao preço não afetam mensalidades já geradas. |
| RN09 | Só se podem eliminar mensalidades pendentes; as pagas só podem ser anuladas. |
| RN10 | Uma mensalidade em atraso é uma mensalidade pendente de um mês anterior ao atual. |

## 3. Requisitos não funcionais

- Linguagem Python 3.10 ou superior, apenas com a biblioteca padrão.
- Interface em linha de comandos, com menus simples.
- Arquitetura em camadas: `menus` (interação), `services` (regras e SQL), `models` (entidades), `database` (ligação e tabelas), `utils` (validação e apresentação).
- Datas no formato `AAAA-MM-DD` e meses no formato `AAAA-MM`.

## 4. Correspondência com o enunciado do Módulo 15

| Requisito do enunciado | Como é cumprido |
|------------------------|-----------------|
| R1 – Objetivo | Gestão de clientes, planos, inscrições e pagamentos de um ginásio. |
| R2 – Menu | Menu principal e submenus (`menus/`), com a função `executar_menu`. |
| R3 – Inserção | RF01 a RF04. |
| R4 – Consulta | Listagens e pesquisa (RF01, RF02, RF03, RF06). |
| R5 – Alteração | Alterar clientes, planos, plano da inscrição e registar/anular pagamentos. |
| R6 – Eliminação | Clientes, planos, inscrições e mensalidades pendentes, com confirmação. As mensalidades pagas não se eliminam, apenas se anulam (RN09), opção tomada para preservar o histórico financeiro. |
| R7 – Validação | Funções `validar_*` em `utils/validacoes.py` e regras de negócio nos serviços. |
| R8 – Persistência | SQLite (`database/fitmanager.db`). |
| R9 – Relatório | Menu Relatórios (RF07). |
| R10 – Tratamento de erros | `try/except sqlite3.Error`, `mensagem_erro` e mensagens `[OK]`/`[ERRO]`. |
