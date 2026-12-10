from database.db import criar_tabelas
from menus.menu_principal import menu_principal


def main():
    """Cria as tabelas (se necessário) e arranca o menu principal."""
    criar_tabelas()
    try:
        menu_principal()
    except (KeyboardInterrupt, EOFError):
        print("\n[AVISO] Aplicação terminada pelo utilizador.")


if __name__ == "__main__":
    main()
