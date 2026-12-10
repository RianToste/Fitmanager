from services import mensalidade_service, pagamento_service
from models.mensalidade import Mensalidade
from models.pagamento import Pagamento
from utils.apresentacao import executar_menu, imprimir_tabela
from utils.validacoes import (confirmar, hoje, mes_atual, pedir, validar_data_nao_futura,
                              validar_id, validar_mes)


def validar_estado(valor):
    """Aceita apenas 'pago' ou 'pendente'."""
    valor = valor.strip().lower()
    if valor not in ("pago", "pendente"):
        raise ValueError("Estado inválido. Use 'pago' ou 'pendente'.")
    return valor


def gerar_mensalidades():
    """Gera as mensalidades pendentes do mês escolhido (por omissão, o mês atual)."""
    mes = pedir("Mês AAAA-MM", validar_mes, atual=mes_atual())
    mensalidade_service.gerar_mensalidades(mes)


def listar_pendentes():
    """Lista as mensalidades por pagar, opcionalmente filtradas por mês."""
    mes = pedir("Mês AAAA-MM (Enter para todos)", validar_mes, opcional=True)
    pendentes = mensalidade_service.listar_pendentes(mes)
    imprimir_tabela(Mensalidade.CABECALHOS, [item.como_linha() for item in pendentes])


def registar_pagamento():
    """Regista o pagamento de uma mensalidade pendente."""
    pagamento_id = pedir("ID da mensalidade", validar_id)
    data = pedir("Data do pagamento AAAA-MM-DD", validar_data_nao_futura, atual=hoje())
    pagamento_service.registar_pagamento(pagamento_id, data)


def anular_pagamento():
    """Anula um pagamento já registado, após confirmação."""
    pagamento_id = pedir("ID do pagamento", validar_id)
    if confirmar("Anular este pagamento?"):
        pagamento_service.anular_pagamento(pagamento_id)
    else:
        print("Operação cancelada.")


def listar_pagamentos():
    """Lista pagamentos filtrando por estado e mês (Enter ignora o filtro)."""
    estado = pedir("Estado (pago/pendente, Enter para todos)", validar_estado, opcional=True)
    mes = pedir("Mês AAAA-MM (Enter para todos)", validar_mes, opcional=True)
    pagamentos = pagamento_service.listar_pagamentos(estado, mes)
    imprimir_tabela(Pagamento.CABECALHOS, [item.como_linha() for item in pagamentos])


def eliminar_mensalidade():
    """Elimina uma mensalidade pendente após confirmação."""
    mensalidade_id = pedir("ID da mensalidade", validar_id)
    if confirmar("Eliminar esta mensalidade?"):
        mensalidade_service.eliminar_mensalidade(mensalidade_id)
    else:
        print("Operação cancelada.")


def menu_pagamentos():
    """Menu de gestão de mensalidades e pagamentos."""
    executar_menu("MENSALIDADES E PAGAMENTOS", {
        "1": ("Gerar mensalidades do mês", gerar_mensalidades),
        "2": ("Listar mensalidades pendentes", listar_pendentes),
        "3": ("Registar pagamento", registar_pagamento),
        "4": ("Anular pagamento", anular_pagamento),
        "5": ("Listar pagamentos", listar_pagamentos),
        "6": ("Eliminar mensalidade pendente", eliminar_mensalidade),
    })
