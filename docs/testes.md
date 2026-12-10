# Testes – Fitmanager

## 1. Estratégia

1. **Testes manuais guiados:** execução real do programa com cenários que incluem dados válidos, dados inválidos e situações de erro. O ecrã completo de cada sessão está guardado em `docs/evidencias/`.
2. **Testes automáticos:** 28 testes `unittest` em `tests/test_fitmanager.py`, executados sobre uma base de dados temporária (nunca tocam em `fitmanager.db`).

```
python -m unittest discover -s tests -t . -v
```

Resultado da última execução: **28 testes, 0 falhas** (`docs/evidencias/06_testes_automaticos.txt`).

## 2. Testes manuais (evidências)

| ID | Funcionalidade | Entrada | Resultado esperado | Resultado | Evidência |
|----|----------------|---------|--------------------|-----------|-----------|
| T01 | Inserir cliente (válido) | Ana Silva, email e telefone válidos | `[OK]` com ID | Passou | 01_clientes.txt |
| T02 | Validar nome | `A` | `[ERRO]` e novo pedido | Passou | 01_clientes.txt |
| T03 | Validar email | `ana-invalido` | `[ERRO]` e novo pedido | Passou | 01_clientes.txt |
| T04 | Validar telefone | `123` | `[ERRO]` e novo pedido | Passou | 01_clientes.txt |
| T05 | Validar data de nascimento | `2999-01-01` | `[ERRO]` (futuro) | Passou | 01_clientes.txt |
| T06 | Email duplicado | email já existente | `[ERRO]` e nada guardado | Passou | 01_clientes.txt |
| T07 | Listar e pesquisar clientes | `bruno` / `zzz` | 1 registo / "Sem registos" | Passou | 01_clientes.txt |
| T08 | Alterar cliente | Enter nos campos a manter, novo telefone | `[OK]` e listagem atualizada | Passou | 01_clientes.txt |
| T09 | Alterar cliente inexistente | ID `99` | `[ERRO]` | Passou | 01_clientes.txt |
| T10 | Eliminar cliente | `n` e depois `s` | Cancelado / `[OK]` | Passou | 01_clientes.txt |
| T11 | Opção de menu inválida; ID não numérico | `9`, `abc` | `[ERRO]` | Passou | 01_clientes.txt |
| T12 | Validar preço do plano | `abc`, `-5` | `[ERRO]` | Passou | 02_planos.txt |
| T13 | Plano duplicado | nome já existente | `[ERRO]` | Passou | 02_planos.txt |
| T14 | Alterar e eliminar plano | preço novo; eliminar plano sem inscrições | `[OK]` | Passou | 02_planos.txt |
| T15 | Segunda inscrição ativa | cliente já inscrito | `[ERRO]` (RN03) | Passou | 03_inscricoes.txt |
| T16 | Inscrição com cliente inexistente / data inválida | ID `99`, `2026-13-45` | `[ERRO]` | Passou | 03_inscricoes.txt |
| T17 | Alterar plano da inscrição | plano `2`; plano `99` | `[OK]` / `[ERRO]` | Passou | 03_inscricoes.txt |
| T18 | Terminar inscrição | data futura; data anterior ao início; data válida | `[ERRO]`, `[ERRO]`, `[OK]` | Passou | 03_inscricoes.txt |
| T19 | Nova inscrição após terminar a anterior | mesmo cliente | `[OK]` | Passou | 03_inscricoes.txt |
| T20 | Eliminar plano com inscrições | plano em uso | `[ERRO]` (RN04) | Passou | 03_inscricoes.txt |
| T21 | Gerar mensalidades | mês inválido; mês válido; repetir | `[ERRO]`; N geradas; 0 geradas | Passou | 04_mensalidades_pagamentos.txt |
| T22 | Registar pagamento | data futura; válida; repetido; ID inexistente | `[ERRO]`; `[OK]`; `[ERRO]`; `[ERRO]` | Passou | 04_mensalidades_pagamentos.txt |
| T23 | Anular pagamento | `n`; `s`; anular um pendente | cancelado; `[OK]`; `[ERRO]` | Passou | 04_mensalidades_pagamentos.txt |
| T24 | Filtros de pagamentos | estado `xpto`; `pago`; sem filtros | `[ERRO]`; lista filtrada; lista completa | Passou | 04_mensalidades_pagamentos.txt |
| T25 | Eliminar mensalidade | paga; pendente | `[ERRO]`; `[OK]` | Passou | 04_mensalidades_pagamentos.txt |
| T26 | Relatórios | resumo, balanço, atrasos, receita por plano | valores coerentes com os dados | Passou | 05_relatorios.txt |
| T27 | Persistência | novo arranque da aplicação | dados anteriores disponíveis | Passou | 05_relatorios.txt (sessão nova) |

## 3. Testes automáticos

| Grupo | O que verifica |
|-------|----------------|
| `TestValidacoes` | Email, telefone, nome, datas, data de nascimento, mês, preço e ID (casos válidos e inválidos). |
| `TestClientes` | Inserir, consultar, email duplicado, pesquisar, atualizar, atualizar inexistente, eliminar, persistência. |
| `TestPlanos` | CRUD, nome duplicado, impossibilidade de eliminar plano com inscrições. |
| `TestInscricoes` | Criar, cliente/plano inexistente, segunda inscrição ativa, alterar plano, terminar, eliminação em cascata. |
| `TestMensalidadesEPagamentos` | Geração sem duplicados, registar/anular, eliminar paga, pagamento inexistente, relatórios, plano sem inscrições. |
