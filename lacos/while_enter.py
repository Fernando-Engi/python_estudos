# Receba uma qtd indefinida de valores correspondentes à "saldo em conta", mas quando o usuário apertar "enter" sem digitar valor algum, o programa para de receber valores e exibe a soma de todos os valores

soma = 0

while True:
    saldo = input("Digite seu saldo em conta: ")

    if saldo == "":
        break

    saldo = float(saldo)
    soma += saldo

print(f"O seu montante é: R${soma:.2f}")