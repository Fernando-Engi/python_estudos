# Exercício 4 — Construção dinâmica de listas
# Receba nomes digitados pelo usuário e armazene-os em uma lista. O programa deve continuar solicitando nomes até que o usuário pressione ENTER sem digitar nada. Ao final, exiba a lista completa.

nomes = []

while True:
    nome = input("Digite um nome: ")

    if nome == "":
        break

    nomes.append(nome)

print(f"A lista final é: {nomes}") 