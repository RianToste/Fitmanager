from services import inscricao_service
from models.inscricao import Inscricao
from utils.apresentacao import executar_menu, imprimir_tabela
from utils.validacoes import confirmar, hoje, pedir, validar_data, validar_data_nao_futura, validar_id


def mostrar_inscricoes(inscricoes):
    """Apresenta uma lista de inscrições em tabela."""
    imprimir_tabela(Inscricao.CABECALHOS, [inscricao.como_linha() for inscricao in inscricoes])


def inserir_inscricao():
    """Inscreve um cliente num plano; a data de início é hoje se não for indicada."""
    cliente_id = pedir("ID do cliente", validar_id)
    plano_id = pedir("ID do plano", validar_id)
    data_inicio = pedir("Data de início AAAA-MM-DD", validar_data, atual=hoje())
    inscricao_service.criar_inscricao(cliente_id, plano_id, data_inicio)


def listar_inscricoes():
    """Lista todas as inscrições (ativas e terminadas)."""
    mostrar_inscricoes(inscricao_service.listar_inscricoes())


def listar_ativas():
    """Lista apenas as inscrições ativas."""
    mostrar_inscricoes(inscricao_service.listar_inscricoes(apenas_ativas=True))


def alterar_plano_inscricao():
    """Muda o plano de uma inscrição ativa."""
    inscricao_id = pedir("ID da inscrição", validar_id)
    novo_plano = pedir("ID do novo plano", validar_id)
    inscricao_service.alterar_plano(inscricao_id, novo_plano)


def terminar_inscricao():
    """Termina uma inscrição ativa na data indicada (por omissão, hoje)."""
    inscricao_id = pedir("ID da inscrição", validar_id)
    data_fim = pedir("Data de fim AAAA-MM-DD", validar_data_nao_futura, atual=hoje())
    inscricao_service.terminar_inscricao(inscricao_id, data_fim)


def eliminar_inscricao():
    """Elimina uma inscrição após confirmação, avisando que apaga os pagamentos associados."""
    inscricao = inscricao_service.obter_inscricao(pedir("ID da inscrição", validar_id))
    if inscricao is None:
        print("[ERRO] Inscrição não encontrada.")
        return

    aviso = f"Eliminar a inscrição de '{inscricao.cliente_nome}' e os seus pagamentos?"
    if confirmar(aviso):
        inscricao_service.eliminar_inscricao(inscricao.id)
    else:
        print("Operação cancelada.")


def menu_inscricoes():
    """Menu de gestão de inscrições."""
    executar_menu("GESTÃO DE INSCRIÇÕES", {
        "1": ("Inscrever cliente num plano", inserir_inscricao),
        "2": ("Listar todas as inscrições", listar_inscricoes),
        "3": ("Listar inscrições ativas", listar_ativas),
        "4": ("Alterar plano de uma inscrição", alterar_plano_inscricao),
        "5": ("Terminar inscrição", terminar_inscricao),
        "6": ("Eliminar inscrição", eliminar_inscricao),
    })
