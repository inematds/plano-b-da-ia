"""Conferência final escrita antes, por quem encomendou. Nenhuma IA pode mudar este arquivo."""
import caixa
assert caixa.subtotal([("caderno", 2, 1500), ("caneta", 3, 250)]) == 3750
assert caixa.desconto(10000, 10) == 1000
assert caixa.desconto(10000, 40) == 1500, "teto de 15%"
assert caixa.frete(20000) == 0 and caixa.frete(19999) == 1990
assert caixa.total([("mochila", 1, 23000)], 15) == 19550 + 1990, "frete olha o valor já com desconto"
assert caixa.total([("mochila", 1, 25000)], 10) == 22500
print("6 de 6 conferências passaram")
