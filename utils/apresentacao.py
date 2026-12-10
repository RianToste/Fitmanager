def titulo(texto):
    """Imprime um título destacado."""
    print(f"\n{'=' * 50}\n  {texto}\n{'=' * 50}")


def formatar_euro(valor):
    """Formata um valor monetário com duas casas decimais e o símbolo €."""
    return f"{valor:.2f} €"


def imprimir_tabela(cabecalhos, linhas):
    """Imprime uma tabela com larguras ajustadas ao conteúdo."""
    if not linhas:
        print("Sem registos para apresentar.")
        return

    larguras = [
        max(len(str(cabecalho)), *(len(str(linha[i])) for linha in linhas))
        for i, cabecalho in enumerate(cabecalhos)
    ]

    def formatar(linha):
        return "  ".join(str(valor).ljust(larguras[i]) for i, valor in enumerate(linha)).rstrip()

    print(formatar(cabecalhos))
    print("  ".join("-" * largura for largura in larguras))
    for linha in linhas:
        print(formatar(linha))
    print(f"\nTotal: {len(linhas)} registo(s).")


def executar_menu(nome, opcoes, texto_saida="Voltar"):
    """Mostra um menu e chama a função da opção escolhida até o utilizador sair."""
    while True:
        titulo(nome)
        for chave, (texto, _) in opcoes.items():
            print(f"  {chave} - {texto}")
        print(f"  0 - {texto_saida}")

        escolha = input("Opção: ").strip()

        if escolha == "0":
            return
        if escolha in opcoes:
            opcoes[escolha][1]()
        else:
            print("[ERRO] Opção inválida. Escolha um número do menu.")
