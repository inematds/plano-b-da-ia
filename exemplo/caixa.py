"""Caixa da loja. Valores em centavos (int)."""

TETO_DESCONTO = 15  # percentual máximo


def subtotal(itens):
    """Soma quantidade * preço de itens (nome, quantidade, preço_em_centavos)."""
    return sum(quantidade * preco for _nome, quantidade, preco in itens)


def desconto(valor, percentual):
    """Valor do desconto em centavos, limitado a TETO_DESCONTO por cento."""
    return valor * min(percentual, TETO_DESCONTO) // 100


def frete(valor_com_desconto):
    """Frete em centavos, grátis a partir de R$ 200,00."""
    return 0 if valor_com_desconto >= 20_000 else 1_990


def total(itens, percentual):
    """Aplica o desconto antes de calcular o frete."""
    valor = subtotal(itens)
    valor_com_desconto = valor - desconto(valor, percentual)
    return valor_com_desconto + frete(valor_com_desconto)
