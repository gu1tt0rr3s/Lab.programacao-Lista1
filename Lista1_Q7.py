pontos = 0

perguntas = [
    "Telefonou para a vítima? [s/n] ",
    "Esteve no local do crime? [s/n] ",
    "Mora perto da vítima? [s/n] ",
    "Devia para a vítima? [s/n] ",
    "Já trabalhou com a vítima? [s/n] ",
]

for pergunta in perguntas:
    resposta = input(pergunta).lower()
    if resposta == "s":
        pontos += 1
        
print(f"Pontuação: {pontos}")
if pontos == 5:
    print("Assassino")
elif pontos >= 3: 
    print("Cúmplice")
elif pontos == 2:
    print("Suspeito")
else:
    print("Inocente")
