from services import cliente_service
from models.cliente import Cliente
from utils.apresentacao import executar_menu, imprimir_tabela
from utils.validacoes import (confirmar, pedir, validar_data_nascimento, validar_email,
                              validar_id, validar_nome, validar_telefone)


def mostrar_clientes(clientes):
    """Apresenta uma lista de clientes em tabela."""
    imprimir_tabela(Cliente.CABECALHOS, [cliente.como_linha() for cliente in clientes])


def inserir_cliente():
    """Pede os dados validados e regista um novo cliente."""
    nome = pedir("Nome", validar_nome)
    email = pedir("Email", validar_email)
    telefone = pedir("Telefone (opcional)", validar_telefone, opcional=True)
    nascimento = pedir("Data de nascimento AAAA-MM-DD", validar_data_nascimento, opcional=False)
    cliente_service.criar_cliente(nome, email, telefone, nascimento)


def listar_clientes():
    """Lista todos os clientes registados."""
    mostrar_clientes(cliente_service.listar_clientes())


def pesquisar_cliente():
    """Pesquisa clientes por parte do nome ou do email."""
    termo = pedir("Nome ou email a pesquisar")
    mostrar_clientes(cliente_service.pesquisar_clientes(termo))


def alterar_cliente():
    """Altera os dados de um cliente; Enter mantém o valor atual."""
    cliente = cliente_service.obter_cliente(pedir("ID do cliente", validar_id))
    if cliente is None:
        print("[ERRO] Cliente não encontrado.")
        return

    nome = pedir("Nome", validar_nome, atual=cliente.nome)
    email = pedir("Email", validar_email, atual=cliente.email)
    telefone = pedir("Telefone", validar_telefone, opcional=True, atual=cliente.telefone)
    nascimento = pedir("Data de nascimento", validar_data_nascimento, opcional=False,
                       atual=cliente.data_nascimento)
    cliente_service.atualizar_cliente(cliente.id, nome, email, telefone, nascimento)


def eliminar_cliente():
    """Elimina um cliente após confirmação, avisando que remove também o seu histórico."""
    cliente = cliente_service.obter_cliente(pedir("ID do cliente", validar_id))
    if cliente is None:
        print("[ERRO] Cliente não encontrado.")
        return

    aviso = f"Eliminar '{cliente.nome}' e todas as suas inscrições e pagamentos?"
    if confirmar(aviso):
        cliente_service.eliminar_cliente(cliente.id)
    else:
        print("Operação cancelada.")


def menu_clientes():
    """Menu de gestão de clientes."""
    executar_menu("GESTÃO DE CLIENTES", {
        "1": ("Inserir cliente", inserir_cliente),
        "2": ("Listar clientes", listar_clientes),
        "3": ("Pesquisar cliente", pesquisar_cliente),
        "4": ("Alterar cliente", alterar_cliente),
        "5": ("Eliminar cliente", eliminar_cliente),
    })