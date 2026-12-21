# idades = [17,32,56,87]
# print(idades)


# #adicionou no fim da lista
# idades.append(32)
# print(idades)



idades = []

while True:
    idade = input("Entre com a idade: ")
    
    if idade == "":
        break
    
    idades.append(int(idade))

print(idades)

#aqui eu entendi que ele vsi pedindo idades ate vc colocar um valor vazio, ai quando coloca vazio, elemostra a lista com os append. só nao peguei mto o pq que tem que usar while true. sei que é "enquanto verdade", mas oq eh enquanto verdade?