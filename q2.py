print("Algoritmo para calcular o valor final de uma compra")
print()

valor_compra = float(input("Informe o valor final da compra, em R$: "))
forma_pgto = int(input("Insira a forma de pagamento clicando (1- Pix ou dinheiro, 2- Cartão, 3- Parcelado em 3 vezes, 4- Parcelado em 4 ou mais): "))

if forma_pgto == 1:
    valor_desconto = valor_compra * (10 / 100)
    valor_final = valor_compra - valor_desconto
    print(f"O valor final a ser pago é: {valor_final:.2f}")

elif forma_pgto == 2:
    valor_desconto2 = valor_compra * (5 / 100)
    valor_final2 = valor_compra - valor_desconto2
    print(f"O valor final a ser pago é: {valor_final2:.2f}")

elif forma_pgto == 3:
    valor_final3 = valor_compra
    print(f"O valor final a ser pago é: {valor_final3:.2f}")

elif forma_pgto == 4:
    valor_acrescimo = valor_compra * (15 / 100)
    valor_final4 = valor_compra + valor_acrescimo
    print(f"O valor final a ser pago é: {valor_final4:.2f}")
