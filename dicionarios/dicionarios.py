# são pares de chave/valor

dados_engi = {

    "nome":"Fernando",
    "filhos":False,
    "sobrenome":"Engi",
    "formacao":["estatistica", "ciencia de dados"],
    "cargos":[
        {"nome":"estagiário", "empresa": "c6 bank"},
        {"nome":"junor", "empresa": "boticario"},
        {"nome":"pleno", "empresa": "revolut"},
        {"nome":"senior", "empresa": "amazon"},
    ]
}
print(dados_engi)

#para pegar o ultimo elemento da lista que ta dentro do dicionario

print(dados_engi["formacao"][-1])

#para pegar a última empresa que eu passei na chave "cargos"

print(dados_engi["cargos"][-1]["empresa"]) #foi na chave "cargos" onde seu valor é uma lista, acessando o ultimo da lista ([-1]) é possível verificar que é um dict, ai é só pesquisar por "empresa" para saber o valor


#para mostrar as chaves
print(f"Chaves: {dados_engi.keys()}")

#para mostrar os valores
print(f"Valores: {dados_engi.values()}")

#para mostrar as chaves e valores
#.items basicamente é uma lista de tuplas que contem (chave,valor)
print(f"Items: {dados_engi.items()}")

#uma maneira de percorrer o dict
for i in dados_engi:
    print(f"{i} --> {dados_engi[i]}")  #nn entendi pq {dados_engi[i]} traz os valores do dict.


#outra maneira de percorrer o dict
for chave, valor in dados_engi.items():
    print(f"{chave} --> {valor}")    #ok entendi, mas preciso de uma exolicação mais didatica e com exemplo.

