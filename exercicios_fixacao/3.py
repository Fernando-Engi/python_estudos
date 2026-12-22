# Escreva um programa que solicite ao usuário frases.
#  Para parar de solicitar frases, ele pode apenas apertar o “Enter”.
# Seu programa deve apresentar cada frase e quantas vezes ela foi repetida.

frases = {}

while True:

    frase = input("Digite sua frase: ")

    for i in frases:
        if i == frase:
            frases[frase] += 1

        else:
            frases[frase] = 1

    if frase == "":
        break

print(frases)



