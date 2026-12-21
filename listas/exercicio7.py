# Exercício 6 — Desafio final: análise de notas
# Receba 5 notas digitadas pelo usuário, armazene todas em uma lista e, ao final, exiba:
# 1. A lista completa de notas.
# 2. A maior nota.
# 3. A menor nota.
# 4. A média da turma.

notas = []

while len(notas) < 5:
   nota = float(input("Digite sua nota: "))
   notas.append(nota)

print(f"A lista de notas é: {notas}, a maior nota é: {max(notas)}, a menor nota é: {min(notas)}, a média é: {sum(notas)/len(notas):.2f}")