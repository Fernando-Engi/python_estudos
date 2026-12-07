# RECEBA 4 ALTURAS EM UM LAÇO DE REPETIÇÃO E REALIZE A SOMA DELAS

soma = 0

qtde_entradas = 4

while qtde_entradas > 0:
    altura=float(input("Digite a Altura: "))
    soma += altura
    qtde_entradas -= 1
    
print(f"Soma das alturas é: {soma}")