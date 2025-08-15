turno = input("Em que turno você estuda? [M-Matutino, V-Vespertino, N-Noturno] ").lower()
if turno == "m":
    print("Bom dia!")    
elif turno == "v":
    print("Boa tarde!")   
elif turno == "n":
    print("Boa noite!")
else:
    print("Digite uma entrada válida.")