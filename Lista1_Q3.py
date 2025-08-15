letra = input("Digite uma letra: ").upper()
if not letra.isalpha() or len(letra) != 1:
    print("Entrada inválida. Digite apenas uma letra.")
elif letra in "AEIOU":
    print(f"A letra {letra} é uma vogal")
else:
    print(f"A letra {letra} é uma consoante")