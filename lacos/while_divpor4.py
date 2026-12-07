## QUAIS NUMEROS SÃO DIVISIVEIS POR 4 NO INTERVALO DE 4 A 100

count = 4
numero = 4

while count <= 100:
    
    resto = count % numero
    
    if resto == 0:
        print(count)
        
    count += 1   