try:
    numeros = []
    for i in range(1, 4):
        n = float(input(f"Digite o {i}° número: "))
        numeros.append(n)
    
    if numeros[0] == numeros[1] == numeros[2]:
        print("Os números são iguais")
    else:
        print(f"O maior número é: {max(numeros)}")
        
except ValueError:
    print("Entrada inválida! Digite apenas números.")
