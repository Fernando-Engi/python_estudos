#Escreva um programa que receba uma lista de numeros do usuario
# e conte qts vzs um nmr especifico aparece na lista
#solicite ao usuario um numero e exiba a contagem

lista = [1,2,3,3,2,1,1,1,1,1,5,6,7,7,6,5]

numero = input("Entre com um número: ")

contador = 0

for i in lista:
    if i == numero:
        contador += 1
        
print("Quantidade de", numero, ":", contador)


#aqui ja foi pro krlh, entendi mais nada, misturou tudo