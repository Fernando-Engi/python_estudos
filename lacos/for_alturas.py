# RECEBA 4 ALTURAS EM UM LAÇO DE REPETIÇÃO E REALIZE A SOMA DELAS

soma = 0

entradas = 4

for i in range(entradas):
    altura = float(input("Digite uma altura: "))

    soma += altura

print(f"A soma das alturas é {soma}")

# Repita 4 vezes, recebendo uma altura a cada repetição, acumulando os valores na variável soma e exibindo o resultado total ao final.