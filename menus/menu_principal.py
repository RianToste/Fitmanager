from menus.menu_clientes import menu_clientes
from menus.menu_inscricoes import menu_inscricoes
from menus.menu_pagamentos import menu_pagamentos
from menus.menu_planos import menu_planos
from menus.menu_relatorios import menu_relatorios
from utils.apresentacao import executar_menu


def menu_principal():
    """Menu inicial que dá acesso a todas as áreas da aplicação."""
    executar_menu("FITMANAGER - GESTÃO DE GINÁSIO", {
        "1": ("Clientes", menu_clientes),
        "2": ("Planos", menu_planos),
        "3": ("Inscrições", menu_inscricoes),
        "4": ("Mensalidades e pagamentos", menu_pagamentos),
        "5": ("Relatórios", menu_relatorios),
    }, texto_saida="Sair")
    print("\nA desligar...")
