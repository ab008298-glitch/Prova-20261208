import csv

polegada_para_metros = 0.0254

arquivo_csv = "hw_25000.csv"
alturas_metros = []

with open(arquivo_csv, mode="r", encoding="utf-8") as arquivo:
    leitor = csv.reader(arquivo)
    for linha in leitor:
        if not linha or len(linha) < 2:
            continue
        try:
            altura_polegadas = float(linha[1].strip())
            altura_metros = altura_polegadas * polegada_para_metros
            alturas_metros.append(altura_metros)
        except ValueError:
            continue
if not alturas_metros:
    print("Nenhuma altura válida encontrada no arquivo")

menor_altura = min(alturas_metros)
maior_altura = max(alturas_metros)
media_alturas = sum(alturas_metros) / len(alturas_metros)

print(f"a) Menor altura: {menor_altura:.2f} m")
print(f"b) Maior altura: {maior_altura:.2f}m ")
print(f"c) Média das alturas: {media_alturas:.2f} m")
