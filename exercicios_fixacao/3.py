# Escreva um programa que solicite ao usuário frases.
#  Para parar de solicitar frases, ele pode apenas apertar o “Enter”.
# Seu programa deve apresentar cada frase e quantas vezes ela foi repetida.

frases = {}

while True:

    frase = input("Digite sua frase: ")

    if frase == "":
            break
    
    if frase not in frases:
          frases[frase] = 1 #essa parte nn ta encaixando, essa exata linha nn sei pq eh assim. copiei do teo soh

    else:
          frases[frase] += 1

   
for chave, valor in frases.items(): #nn entendi o pq do .items, me confundiu
      print(f"A frase {chave} apareceu {valor} vezes")



