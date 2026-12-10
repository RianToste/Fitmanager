from services import relatorio_service
from utils.apresentacao import executar_menu, formatar_euro, imprimir_tabela, titulo
from utils.validacoes import mes_atual, pedir, validar_mes


def relatorio_geral():
    """Mostra os totais gerais do ginásio."""
    dados = relatorio_service.resumo_geral()
    if dados is None:
        return

    clientes, planos, ativas, receita = dados
    titulo("RESUMO GERAL")
    print(f"Clientes registados      : {clientes}")
    print(f"Planos disponíveis       : {planos}")
    print(f"Inscrições ativas        : {ativas}")
    print(f"Receita mensal prevista  : {formatar_euro(receita)}")


def relatorio_mensal():
    """Mostra o balanço de cobranças de um mês."""
    mes = pedir("Mês AAAA-MM", validar_mes, atual=mes_atual())
    dados = relatorio_service.resumo_mensal(mes)
    if dados is None:
        return

    pagas, total_pago, pendentes, total_pendente = dados
    total = pagas + pendentes
    taxa = (pagas / total * 100) if total else 0

    titulo(f"BALANÇO DE {mes}")
    print(f"Mensalidades pagas       : {pagas} ({formatar_euro(total_pago)})")
    print(f"Mensalidades pendentes   : {pendentes} ({formatar_euro(total_pendente)})")
    print(f"Taxa de cobrança         : {taxa:.1f}%")


def relatorio_atrasos():
    """Lista as mensalidades pendentes de meses anteriores ao atual."""
    atrasos = relatorio_service.mensalidades_em_atraso(mes_atual())
    titulo("MENSALIDADES EM ATRASO")
    linhas = [(cliente, telefone, mes, formatar_euro(valor)) for cliente, telefone, mes, valor in atrasos]
    imprimir_tabela(("Cliente", "Telefone", "Mês", "Valor"), linhas)
    if atrasos:
        print(f"Valor total em atraso: {formatar_euro(sum(valor for *_, valor in atrasos))}")


def relatorio_planos():
    """Mostra o número de inscrições ativas e a receita prevista por plano."""
    titulo("RECEITA POR PLANO")
    linhas = [(plano, ativas, formatar_euro(receita))
              for plano, ativas, receita in relatorio_service.receita_por_plano()]
    imprimir_tabela(("Plano", "Inscrições ativas", "Receita mensal"), linhas)


def menu_relatorios():
    """Menu de relatórios."""
    executar_menu("RELATÓRIOS", {
        "1": ("Resumo geral", relatorio_geral),
        "2": ("Balanço mensal", relatorio_mensal),
        "3": ("Mensalidades em atraso", relatorio_atrasos),
        "4": ("Receita por plano", relatorio_planos),
    })
