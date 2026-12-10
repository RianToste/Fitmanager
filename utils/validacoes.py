import re
from datetime import date, datetime

PADRAO_EMAIL = re.compile(r"^[\w.+-]+@[\w-]+(\.[\w-]+)+$")
PADRAO_TELEFONE = re.compile(r"^\+?\d{9,15}$")


def hoje():
    """Devolve a data de hoje no formato AAAA-MM-DD."""
    return date.today().isoformat()


def mes_atual():
    """Devolve o mês atual no formato AAAA-MM."""
    return date.today().strftime("%Y-%m")


def validar_nome(valor):
    """Nome com 2 a 100 caracteres e sem números."""
    valor = valor.strip()
    if not 2 <= len(valor) <= 100:
        raise ValueError("O nome deve ter entre 2 e 100 caracteres.")
    if any(caracter.isdigit() for caracter in valor):
        raise ValueError("O nome não pode conter números.")
    return valor


def validar_email(valor):
    """Email com formato válido (utilizador@dominio.ext), guardado em minúsculas."""
    valor = valor.strip().lower()
    if len(valor) > 150 or not PADRAO_EMAIL.match(valor):
        raise ValueError("Email inválido. Exemplo: nome@dominio.pt")
    return valor


def validar_telefone(valor):
    """Telefone com 9 a 15 dígitos, com + inicial opcional."""
    valor = valor.replace(" ", "")
    if not PADRAO_TELEFONE.match(valor):
        raise ValueError("Telefone inválido. Use 9 a 15 dígitos (ex.: 912345678).")
    return valor


def validar_data(valor):
    """Data real no formato AAAA-MM-DD."""
    try:
        return datetime.strptime(valor.strip(), "%Y-%m-%d").date().isoformat()
    except ValueError:
        raise ValueError("Data inválida. Use o formato AAAA-MM-DD (ex.: 2026-12-31).")


def validar_data_nascimento(valor):
    """Data não futura e que corresponda a uma idade entre 12 e 100 anos."""
    data = date.fromisoformat(validar_data(valor))
    idade = (date.today() - data).days // 365
    if data > date.today():
        raise ValueError("A data de nascimento não pode ser no futuro.")
    if not 12 <= idade <= 100:
        raise ValueError("A idade do cliente deve estar entre 12 e 100 anos.")
    return data.isoformat()


def validar_data_nao_futura(valor):
    """Data válida que não seja posterior a hoje."""
    data = validar_data(valor)
    if data > hoje():
        raise ValueError("A data não pode ser no futuro.")
    return data


def validar_mes(valor):
    """Mês no formato AAAA-MM."""
    try:
        return datetime.strptime(valor.strip(), "%Y-%m").strftime("%Y-%m")
    except ValueError:
        raise ValueError("Mês inválido. Use o formato AAAA-MM (ex.: 2026-12).")


def validar_preco(valor):
    """Preço positivo até 9999.99, com duas casas decimais."""
    try:
        numero = round(float(valor.replace(",", ".")), 2)
    except ValueError:
        raise ValueError("Preço inválido. Introduza um número (ex.: 29.90).")
    if not 0 < numero <= 9999.99:
        raise ValueError("O preço deve ser maior que 0 e no máximo 9999.99.")
    return numero


def validar_id(valor):
    """Número inteiro positivo, usado para identificar registos."""
    if not valor.strip().isdigit() or int(valor) <= 0:
        raise ValueError("Introduza um número inteiro positivo.")
    return int(valor)


def validar_descricao(valor):
    """Texto com no máximo 255 caracteres."""
    if len(valor.strip()) > 255:
        raise ValueError("A descrição não pode ter mais de 255 caracteres.")
    return valor.strip()


def pedir(texto, validador=None, opcional=False, atual=None):
    """Pede um dado até ser válido; com valor atual, Enter mantém-no (edição)."""
    sufixo = f" [{atual}]" if atual not in (None, "") else ""

    while True:
        valor = input(f"{texto}{sufixo}: ").strip()

        if valor == "":
            if atual not in (None, ""):
                return atual
            if opcional:
                return None
            print("[ERRO] Este campo é obrigatório.")
            continue

        try:
            return validador(valor) if validador else valor
        except ValueError as erro:
            print(f"[ERRO] {erro}")


def confirmar(pergunta):
    """Pede confirmação (s/n) e devolve True apenas para 's'."""
    while True:
        resposta = input(f"{pergunta} (s/n): ").strip().lower()
        if resposta in ("s", "n"):
            return resposta == "s"
        print("[ERRO] Responda apenas com 's' ou 'n'.")
