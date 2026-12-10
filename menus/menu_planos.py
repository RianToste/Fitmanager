from services import plano_service
from models.plano import Plano
from utils.apresentacao import executar_menu, imprimir_tabela
from utils.validacoes import confirmar, pedir, validar_descricao, validar_id, validar_nome, validar_preco


def inserir_plano():
    """Pede os dados validados e regista um novo plano."""
    nome = pedir("Nome do plano", validar_nome)
    preco = pedir("Preço mensal (€)", validar_preco)
    descricao = pedir("Descrição (opcional)", validar_descricao, opcional=True)
    plano_service.criar_plano(nome, preco, descricao)


def listar_planos():
    """Lista todos os planos disponíveis."""
    planos = plano_service.listar_planos()
    imprimir_tabela(Plano.CABECALHOS, [plano.como_linha() for plano in planos])


def alterar_plano():
    """Altera os dados de um plano; Enter mantém o valor atual."""
    plano = plano_service.obter_plano(pedir("ID do plano", validar_id))
    if plano is None:
        print("[ERRO] Plano não encontrado.")
        return

    nome = pedir("Nome do plano", validar_nome, atual=plano.nome)
    preco = pedir("Preço mensal (€)", validar_preco, atual=plano.preco_mensal)
    descricao = pedir("Descrição", validar_descricao, opcional=True, atual=plano.descricao)
    plano_service.atualizar_plano(plano.id, nome, preco, descricao)


def eliminar_plano():
    """Elimina um plano após confirmação (só se não tiver inscrições)."""
    plano = plano_service.obter_plano(pedir("ID do plano", validar_id))
    if plano is None:
        print("[ERRO] Plano não encontrado.")
        return

    if confirmar(f"Eliminar o plano '{plano.nome}'?"):
        plano_service.eliminar_plano(plano.id)
    else:
        print("Operação cancelada.")


def menu_planos():
    """Menu de gestão de planos."""
    executar_menu("GESTÃO DE PLANOS", {
        "1": ("Inserir plano", inserir_plano),
        "2": ("Listar planos", listar_planos),
        "3": ("Alterar plano", alterar_plano),
        "4": ("Eliminar plano", eliminar_plano),
    })
