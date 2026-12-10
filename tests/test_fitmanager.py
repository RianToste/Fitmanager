import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from database import db
from services import (cliente_service, inscricao_service, mensalidade_service,
                      pagamento_service, plano_service, relatorio_service)
from utils import validacoes


def capturar(funcao, *argumentos):
    """Executa uma função e devolve (resultado, texto escrito no ecrã)."""
    saida = io.StringIO()
    with contextlib.redirect_stdout(saida):
        resultado = funcao(*argumentos)
    return resultado, saida.getvalue()


class BaseTeste(unittest.TestCase):
    """Cria uma base de dados temporária e vazia para cada teste."""

    def setUp(self):
        self.pasta = tempfile.TemporaryDirectory()
        self.original = db.DB_PATH
        db.DB_PATH = Path(self.pasta.name) / "teste.db"
        capturar(db.criar_tabelas)

    def tearDown(self):
        db.DB_PATH = self.original
        self.pasta.cleanup()

    def novo_cliente(self, nome="Ana Silva", email="ana@exemplo.pt"):
        return capturar(cliente_service.criar_cliente, nome, email, "912345678", "1995-05-20")[0]

    def novo_plano(self, nome="Standard", preco=29.9):
        return capturar(plano_service.criar_plano, nome, preco, "Acesso total")[0]

    def nova_inscricao(self, cliente_id, plano_id, inicio="2026-01-10"):
        return capturar(inscricao_service.criar_inscricao, cliente_id, plano_id, inicio)[0]


class TestValidacoes(unittest.TestCase):
    def test_email_valido_e_invalido(self):
        self.assertEqual(validacoes.validar_email(" Ana@Exemplo.PT "), "ana@exemplo.pt")
        for invalido in ("ana", "ana@", "ana@dominio", "@dominio.pt"):
            with self.assertRaises(ValueError):
                validacoes.validar_email(invalido)

    def test_telefone(self):
        self.assertEqual(validacoes.validar_telefone("912 345 678"), "912345678")
        with self.assertRaises(ValueError):
            validacoes.validar_telefone("12345")
        with self.assertRaises(ValueError):
            validacoes.validar_telefone("91234abcd")

    def test_nome(self):
        self.assertEqual(validacoes.validar_nome("  Rui Costa "), "Rui Costa")
        for invalido in ("A", "Rui2", ""):
            with self.assertRaises(ValueError):
                validacoes.validar_nome(invalido)

    def test_datas(self):
        self.assertEqual(validacoes.validar_data("2026-02-28"), "2026-02-28")
        for invalida in ("2026-02-30", "28/02/2026", "abc"):
            with self.assertRaises(ValueError):
                validacoes.validar_data(invalida)

    def test_data_nascimento(self):
        with self.assertRaises(ValueError):
            validacoes.validar_data_nascimento("2999-01-01")
        with self.assertRaises(ValueError):
            validacoes.validar_data_nascimento("1850-01-01")
        self.assertEqual(validacoes.validar_data_nascimento("1990-03-15"), "1990-03-15")

    def test_mes_e_preco(self):
        self.assertEqual(validacoes.validar_mes("2026-12"), "2026-12")
        with self.assertRaises(ValueError):
            validacoes.validar_mes("2026-13")
        self.assertEqual(validacoes.validar_preco("29,90"), 29.9)
        for invalido in ("0", "-5", "abc", "10000"):
            with self.assertRaises(ValueError):
                validacoes.validar_preco(invalido)

    def test_id(self):
        self.assertEqual(validacoes.validar_id("7"), 7)
        for invalido in ("0", "-1", "x", ""):
            with self.assertRaises(ValueError):
                validacoes.validar_id(invalido)


class TestClientes(BaseTeste):
    def test_inserir_e_consultar(self):
        cliente_id = self.novo_cliente()
        cliente = cliente_service.obter_cliente(cliente_id)
        self.assertEqual(cliente.nome, "Ana Silva")
        self.assertEqual(len(cliente_service.listar_clientes()), 1)

    def test_email_duplicado_e_tratado(self):
        self.novo_cliente()
        resultado, saida = capturar(cliente_service.criar_cliente, "Outra", "ana@exemplo.pt", None, None)
        self.assertIsNone(resultado)
        self.assertIn("Já existe um cliente com esse email", saida)

    def test_pesquisar(self):
        self.novo_cliente("Ana Silva", "ana@exemplo.pt")
        self.novo_cliente("Rui Costa", "rui@exemplo.pt")
        self.assertEqual([c.nome for c in cliente_service.pesquisar_clientes("rui")], ["Rui Costa"])
        self.assertEqual(cliente_service.pesquisar_clientes("zzz"), [])

    def test_atualizar(self):
        cliente_id = self.novo_cliente()
        ok, _ = capturar(cliente_service.atualizar_cliente, cliente_id, "Ana Pereira",
                         "ana@exemplo.pt", None, None)
        self.assertTrue(ok)
        self.assertEqual(cliente_service.obter_cliente(cliente_id).nome, "Ana Pereira")

    def test_atualizar_inexistente(self):
        ok, saida = capturar(cliente_service.atualizar_cliente, 99, "X Y", "x@y.pt", None, None)
        self.assertFalse(ok)
        self.assertIn("Cliente não encontrado", saida)

    def test_eliminar(self):
        cliente_id = self.novo_cliente()
        self.assertTrue(capturar(cliente_service.eliminar_cliente, cliente_id)[0])
        self.assertIsNone(cliente_service.obter_cliente(cliente_id))
        self.assertFalse(capturar(cliente_service.eliminar_cliente, cliente_id)[0])

    def test_persistencia_apos_nova_ligacao(self):
        self.novo_cliente()
        linhas = db.consultar("SELECT nome FROM clientes")
        self.assertEqual(linhas, [("Ana Silva",)])


class TestPlanos(BaseTeste):
    def test_crud_basico(self):
        plano_id = self.novo_plano()
        self.assertEqual(plano_service.obter_plano(plano_id).preco_mensal, 29.9)
        ok, _ = capturar(plano_service.atualizar_plano, plano_id, "Standard", 34.5, None)
        self.assertTrue(ok)
        self.assertEqual(plano_service.obter_plano(plano_id).preco_mensal, 34.5)
        self.assertTrue(capturar(plano_service.eliminar_plano, plano_id)[0])

    def test_nome_duplicado(self):
        self.novo_plano()
        resultado, saida = capturar(plano_service.criar_plano, "Standard", 10, None)
        self.assertIsNone(resultado)
        self.assertIn("Já existe um plano com esse nome", saida)

    def test_nao_elimina_plano_com_inscricoes(self):
        plano_id = self.novo_plano()
        self.nova_inscricao(self.novo_cliente(), plano_id)
        ok, saida = capturar(plano_service.eliminar_plano, plano_id)
        self.assertFalse(ok)
        self.assertIn("existem registos associados", saida)


class TestInscricoes(BaseTeste):
    def test_criar_e_listar(self):
        inscricao_id = self.nova_inscricao(self.novo_cliente(), self.novo_plano())
        inscricao = inscricao_service.obter_inscricao(inscricao_id)
        self.assertEqual((inscricao.cliente_nome, inscricao.plano_nome), ("Ana Silva", "Standard"))
        self.assertEqual(len(inscricao_service.listar_inscricoes(apenas_ativas=True)), 1)

    def test_cliente_ou_plano_inexistente(self):
        resultado, saida = capturar(inscricao_service.criar_inscricao, 99, 99, "2026-01-01")
        self.assertIsNone(resultado)
        self.assertIn("Cliente não encontrado", saida)

    def test_segunda_inscricao_ativa_recusada(self):
        cliente_id, plano_id = self.novo_cliente(), self.novo_plano()
        self.nova_inscricao(cliente_id, plano_id)
        resultado, saida = capturar(inscricao_service.criar_inscricao, cliente_id, plano_id, "2026-02-01")
        self.assertIsNone(resultado)
        self.assertIn("já tem uma inscrição ativa", saida)

    def test_alterar_plano_e_terminar(self):
        cliente_id, plano_a = self.novo_cliente(), self.novo_plano()
        plano_b = self.novo_plano("Premium", 49.9)
        inscricao_id = self.nova_inscricao(cliente_id, plano_a)
        self.assertTrue(capturar(inscricao_service.alterar_plano, inscricao_id, plano_b)[0])
        self.assertEqual(inscricao_service.obter_inscricao(inscricao_id).plano_nome, "Premium")

        ok, saida = capturar(inscricao_service.terminar_inscricao, inscricao_id, "2025-01-01")
        self.assertFalse(ok)
        self.assertIn("anterior à data de início", saida)
        self.assertTrue(capturar(inscricao_service.terminar_inscricao, inscricao_id, "2026-06-30")[0])
        self.assertFalse(inscricao_service.obter_inscricao(inscricao_id).ativa)
        self.assertFalse(capturar(inscricao_service.alterar_plano, inscricao_id, plano_a)[0])

    def test_eliminar_cliente_remove_inscricoes_e_pagamentos(self):
        cliente_id = self.novo_cliente()
        self.nova_inscricao(cliente_id, self.novo_plano())
        capturar(mensalidade_service.gerar_mensalidades, "2026-03")
        capturar(cliente_service.eliminar_cliente, cliente_id)
        self.assertEqual(db.consultar("SELECT COUNT(*) FROM inscricoes")[0][0], 0)
        self.assertEqual(db.consultar("SELECT COUNT(*) FROM pagamentos")[0][0], 0)


class TestMensalidadesEPagamentos(BaseTeste):
    def preparar(self):
        plano_id = self.novo_plano()
        self.nova_inscricao(self.novo_cliente("Ana Silva", "ana@exemplo.pt"), plano_id, "2026-01-10")
        self.nova_inscricao(self.novo_cliente("Rui Costa", "rui@exemplo.pt"), plano_id, "2026-05-01")

    def test_gerar_nao_duplica(self):
        self.preparar()
        self.assertEqual(capturar(mensalidade_service.gerar_mensalidades, "2026-03")[0], 1)
        self.assertEqual(capturar(mensalidade_service.gerar_mensalidades, "2026-03")[0], 0)
        self.assertEqual(capturar(mensalidade_service.gerar_mensalidades, "2026-06")[0], 2)

    def test_registar_e_anular_pagamento(self):
        self.preparar()
        capturar(mensalidade_service.gerar_mensalidades, "2026-03")
        pendente = mensalidade_service.listar_pendentes("2026-03")[0]

        self.assertTrue(capturar(pagamento_service.registar_pagamento, pendente.id, "2026-03-05")[0])
        pagamento = pagamento_service.obter_pagamento(pendente.id)
        self.assertEqual((pagamento.estado, pagamento.data_pagamento), ("pago", "2026-03-05"))

        ok, saida = capturar(pagamento_service.registar_pagamento, pendente.id, "2026-03-06")
        self.assertFalse(ok)
        self.assertIn("já se encontra paga", saida)

        self.assertTrue(capturar(pagamento_service.anular_pagamento, pendente.id)[0])
        self.assertEqual(pagamento_service.obter_pagamento(pendente.id).estado, "pendente")

    def test_nao_elimina_mensalidade_paga(self):
        self.preparar()
        capturar(mensalidade_service.gerar_mensalidades, "2026-03")
        pendente = mensalidade_service.listar_pendentes()[0]
        capturar(pagamento_service.registar_pagamento, pendente.id, "2026-03-05")
        ok, saida = capturar(mensalidade_service.eliminar_mensalidade, pendente.id)
        self.assertFalse(ok)
        self.assertIn("não podem ser eliminadas", saida)

    def test_pagamento_inexistente(self):
        ok, saida = capturar(pagamento_service.registar_pagamento, 999, "2026-03-05")
        self.assertFalse(ok)
        self.assertIn("Mensalidade não encontrada", saida)

    def test_relatorios(self):
        self.preparar()
        capturar(mensalidade_service.gerar_mensalidades, "2026-06")
        primeiro = mensalidade_service.listar_pendentes("2026-06")[0]
        capturar(pagamento_service.registar_pagamento, primeiro.id, "2026-06-02")

        pagas, total_pago, pendentes, total_pendente = relatorio_service.resumo_mensal("2026-06")
        self.assertEqual((pagas, pendentes), (1, 1))
        self.assertAlmostEqual(total_pago + total_pendente, 59.8)

        clientes, planos, ativas, receita = relatorio_service.resumo_geral()
        self.assertEqual((clientes, planos, ativas), (2, 1, 2))
        self.assertAlmostEqual(receita, 59.8)

        self.assertEqual(len(relatorio_service.mensalidades_em_atraso("2026-07")), 1)
        self.assertEqual(relatorio_service.receita_por_plano()[0][1], 2)

    def test_plano_sem_inscricoes_tem_receita_zero(self):
        self.novo_plano("Vazio", 20)
        self.assertEqual(relatorio_service.receita_por_plano(), [("Vazio", 0, 0)])


if __name__ == "__main__":
    unittest.main()
