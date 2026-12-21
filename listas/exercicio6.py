# Exercício 5 — Contagem de elementos
# Dada uma lista de números inteiros, solicite ao usuário um número e conte quantas vezes esse número aparece na lista. Ao final, exiba a quantidade de ocorrências.

# Conceitos: for, if e contador.

numeros = [1,2,3,4,3,2,2,2,4,4,6,6,7,7,1,1,1,1,2,2,2,3,3,3,4]

contador = 0

numero = int(input("Digite um número inteiro: "))

for i in numeros:
    if i == numero:
        contador += 1
        
print(contador)
        

    