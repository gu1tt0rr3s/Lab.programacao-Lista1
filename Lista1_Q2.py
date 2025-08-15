numero1 = float(input("Informe um número: "))
numero2 = float(input("Informe outro número: "))
if numero1 > numero2:
    print(f"O maior número é {numero1}")
elif numero2 > numero1:
    print(f"O maior número é {numero2}")
elif numero1 == numero2:
    print("Os números são iguais")