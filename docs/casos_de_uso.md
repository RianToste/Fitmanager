# Casos de uso – Fitmanager

**Ator principal:** Rececionista/Administrador do ginásio (único utilizador da aplicação).

| ID | Caso de uso | Requisitos |
|----|-------------|------------|
| UC01 | Registar cliente | RF01, RF08 |
| UC02 | Consultar e pesquisar clientes | RF01 |
| UC03 | Alterar cliente | RF01, RF08 |
| UC04 | Eliminar cliente | RF01 |
| UC05 | Gerir planos | RF02 |
| UC06 | Inscrever cliente num plano | RF03 |
| UC07 | Alterar plano ou terminar inscrição | RF03 |
| UC08 | Gerar mensalidades do mês | RF04 |
| UC09 | Registar pagamento | RF05 |
| UC10 | Anular pagamento | RF05 |
| UC11 | Consultar mensalidades e pagamentos | RF06 |
| UC12 | Consultar relatórios | RF07 |

---

## UC01 – Registar cliente
- **Pré-condição:** aplicação iniciada.
- **Fluxo principal:** 1) Menu Clientes → Inserir. 2) O utilizador indica nome, email, telefone e data de nascimento (os dois últimos opcionais). 3) O sistema valida cada campo. 4) O sistema guarda o cliente e mostra `[OK]` com o ID.
- **Fluxos alternativos:** (3a) Dado inválido: o sistema mostra `[ERRO]` e volta a pedir o mesmo campo. (4a) Email já registado: o sistema mostra `[ERRO]` e não guarda.

## UC02 – Consultar e pesquisar clientes
- **Fluxo principal:** Menu Clientes → Listar (todos) ou Pesquisar (parte do nome ou email); o sistema mostra uma tabela.
- **Alternativo:** sem resultados → mensagem "Sem registos para apresentar".

## UC03 – Alterar cliente
- **Fluxo principal:** 1) Indicar o ID. 2) O sistema mostra o valor atual de cada campo. 3) Enter mantém o valor, ou o utilizador escreve um novo. 4) O sistema valida e atualiza.
- **Alternativos:** ID inexistente → `[ERRO]`; email para outro cliente → `[ERRO]`.

## UC04 – Eliminar cliente
- **Fluxo principal:** indicar o ID; o sistema avisa que as inscrições e pagamentos serão eliminados e pede confirmação (s/n); se `s`, elimina.
- **Alternativos:** `n` → operação cancelada; ID inexistente → `[ERRO]`.

## UC05 – Gerir planos
- **Fluxo principal:** Menu Planos → inserir, listar, alterar ou eliminar, com validação do nome (único) e do preço (> 0).
- **Alternativo:** plano com inscrições → eliminação recusada com `[ERRO]` (RN04).

## UC06 – Inscrever cliente num plano
- **Pré-condição:** existem o cliente e o plano.
- **Fluxo principal:** indicar IDs do cliente e do plano e a data de início (por omissão, hoje); o sistema guarda a inscrição como ativa.
- **Alternativos:** cliente/plano inexistente → `[ERRO]`; cliente já com inscrição ativa → `[ERRO]` (RN03).

## UC07 – Alterar plano ou terminar inscrição
- **Fluxo principal:** alterar o plano de uma inscrição ativa, ou terminá-la com uma data de fim.
- **Alternativos:** inscrição já terminada → `[ERRO]`; data de fim anterior ao início ou futura → `[ERRO]`.

## UC08 – Gerar mensalidades do mês
- **Fluxo principal:** indicar o mês (por omissão, o atual); o sistema cria uma mensalidade pendente por inscrição ativa e indica quantas criou.
- **Alternativo:** repetir o mesmo mês não cria duplicados (indica 0) (RN06).

## UC09 – Registar pagamento
- **Fluxo principal:** indicar o ID da mensalidade e a data (por omissão, hoje); o sistema marca como `pago`.
- **Alternativos:** ID inexistente → `[ERRO]`; mensalidade já paga → `[ERRO]`; data futura → `[ERRO]`.

## UC10 – Anular pagamento
- **Fluxo principal:** indicar o ID, confirmar; a mensalidade volta a `pendente` e a data é removida.
- **Alternativo:** pagamento ainda pendente → `[ERRO]`.

## UC11 – Consultar mensalidades e pagamentos
- **Fluxo principal:** listar pendentes (filtro por mês) ou pagamentos (filtros por estado e mês). Também é possível eliminar mensalidades pendentes (as pagas são recusadas).

## UC12 – Consultar relatórios
- **Fluxo principal:** escolher resumo geral, balanço mensal (pagas, pendentes e taxa de cobrança), mensalidades em atraso ou receita por plano.
