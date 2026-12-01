"""Calculadora simples para uma área retangular de pavimentação."""

from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


def ler_numero(mensagem):
    """Pede um número positivo, aceitando ponto ou vírgula decimal."""
    while True:
        entrada = input(mensagem).strip().replace(",", ".")
        try:
            numero = Decimal(entrada)
            if numero.is_finite() and numero > 0:
                return numero
        except InvalidOperation:
            pass
        print("Digite um número maior que zero, como 10 ou 10,5.")


def calcular_pavimentacao(comprimento, largura, preco_m2):
    """Retorna a área em m² e o custo, usando valores Decimal positivos."""
    valores = (comprimento, largura, preco_m2)
    if any(not valor.is_finite() or valor <= 0 for valor in valores):
        raise ValueError("As medidas e o preço devem ser positivos e finitos.")
    area = comprimento * largura
    custo = area * preco_m2
    return area, custo


def formatar_numero(valor):
    """Exibe duas casas decimais no formato brasileiro."""
    arredondado = valor.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return f"{arredondado:,.2f}".translate(str.maketrans({",": ".", ".": ","}))


def main():
    print("=== Calculadora de pavimentação ===")
    print("Informe uma área retangular. Use números sem separador de milhar.\n")

    comprimento = ler_numero("Comprimento (metros): ")
    largura = ler_numero("Largura (metros): ")
    preco_m2 = ler_numero("Preço por m² (R$): ")

    area, custo = calcular_pavimentacao(comprimento, largura, preco_m2)

    print("\n=== Resultado ===")
    print(f"Área: {formatar_numero(area)} m²")
    print(f"Custo estimado: R$ {formatar_numero(custo)}")
    print("\nO custo considera apenas a área multiplicada pelo preço informado.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nCalculadora encerrada.")
