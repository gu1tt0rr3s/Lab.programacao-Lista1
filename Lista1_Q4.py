contador = 1
notas = []

while contador <= 2:
    try:
        nota = float(input(f"Digite a nota {contador}: "))
        notas.append(nota)
        contador += 1
    except ValueError:
        print("Entrada inválida. Digite apenas números")

media = sum(notas)/2 
if media == 10:
    print(f"Média: {media}\nAprovado com distinção")
elif media >= 7:
    print(f"Média: {media}\nAprovado")
else:
    print(f"Média: {media}\nReprovado")