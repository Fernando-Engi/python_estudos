#uma maneira de definir listas

idades = [28, 42, 43, 45, 49, 38]

print(idades)

#soma idades
print("soma idades: ", sum(idades))

#len mostra a qtd de elementos
print(f"Tamanho da lista: {len(idades)}")


#media
print(f"a media é: {sum(idades)/len(idades)}")




engi = ["Fernando", "Engi", 20, False, "Casado", "Anna", 1800]

#se tem filho
print(engi[3])

#nome
print(engi[0])

#namorada
print(engi[5])





engi = [
            "Fernando Engi",
            20,
            False,
            "Casado",
            "Anna", 
            ["Ana", "Maria", "Claudia"],
            ["estagiário", "junior", "pleno", "senior", "CEO"],
            [1500, 4000, 6000, 10000, 30000]
        ] 

# a lista tem 7 elementos, então se eu quiser puxar o último, é só fazer len - 1

qtd_elementos = len(engi)
ultimo_elemento = qtd_elementos - 1

print(engi[ultimo_elemento][0])  # aqui eu consultei meu salario como estagiario, indo no ultimo elemento e pegando o primeiro elemento dessa lista


#para achar o ultimo elemento do ultimo elemento

salario = engi[ultimo_elemento]
qtd_salario = len(salario)
print(salario[qtd_salario - 1])


# de forma mais simples

print(engi[-1][-1]) # o -1 serve para acessar o ultimo itens da lista, -2 o antipenultimo, etc...


# Para pegar os 4 primeiros elementos:

print(engi[0:4])

# acessar os 2 ultimos cargos

print(engi[6][3:5])


# téo ensinou o start stop tbm. ficou claro. engi[start:stop]
# se ocultar o start, significa que quer iniciar do inicio da lista, se ocultar o stop, significa que vai ate o fim da lista.


#ao contrario nn (entendi mt bem!)
salarios =  engi[7]

print(salarios[::-1])
