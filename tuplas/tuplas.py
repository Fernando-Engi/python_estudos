# tupla basicamente é uma liista imutável

tupla_engi = ("Fernando", "Engi", 20, "Plotcopias", ["Maria", "Débora"])

#tupla nn da para alterar, nn da para usar .append nem nada
print(tupla_engi)
#Mas se houver uma lista dentro dessa tupla, é possível alterar a lista

tupla_engi[-1].append("Júlia")

print(tupla_engi)