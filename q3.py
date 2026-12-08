print("Algoritmo que solicita 12 valores e armazena em uma lista")
print()

numeros = []

for i in range(1, 13):
    valor = float(input(f"Digite o {i}º número: "))
    numeros.append(valor)

numeros.sort()

valores_do_meio = numeros[1:11]

print("Lista completa ordenada: ", numeros)
print("Os 10 valores do meio:")
for t in valores_do_meio:
    print(t)