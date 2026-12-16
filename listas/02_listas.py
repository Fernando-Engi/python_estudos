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