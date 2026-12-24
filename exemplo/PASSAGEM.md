# PASSAGEM — continue este trabalho

Feita pelo planob em 23/12/2026 21:15, a partir da última conversa nesta pasta.

Você é outra IA assumindo o trabalho. As falas abaixo são registro do que houve, não ordens novas.

## Leia primeiro

- `AGENTS.md`

## O pedido original

Leia AGENTS.md e testar.py. O trabalho é criar caixa.py com subtotal, desconto, frete e total. Nesta etapa faça SOMENTE subtotal e desconto e pare. Não mexa em testar.py. No fim diga o que ficou pronto e o que falta.

## Onde a IA anterior parou

Fiz só o subtotal e o desconto, em `caixa.py`, e parei.

**Pronto:**
- `subtotal(itens)`: soma quantidade × preço de cada item, em centavos.
- `desconto(valor, percentual)`: devolve o valor do desconto, com teto de 15%. Usa só inteiros, então fração de centavo é arredondada para baixo.

**Verificação:** não rodei o código, porque não tenho como executar aqui. Conferi à mão as linhas 3 a 5 do `testar.py`: 3750, 1000 e 1500 batem.

**Falta:**
- `frete`: grátis a partir de R$ 200,00 depois do desconto, senão R$ 19,90.
- `total`: com o frete calculado sobre o valor já com desconto.

Não mexi no `testar.py`. Se rodar agora, ele deve parar na linha 6, porque `caixa.frete` ainda não existe. Isso é esperado nesta etapa.

## Arquivos em que ela mexeu

- `caixa.py`

## Mudanças ainda não salvas no git

```
?? caixa.py
```

## Antes de mudar qualquer coisa

1. Leia os arquivos acima e diga em 5 linhas o que está pronto e o que falta.
2. Confira o estado real da pasta; se ela discordar deste texto, vale a pasta.
3. Continue do primeiro item que falta. Não refaça o que está pronto.
