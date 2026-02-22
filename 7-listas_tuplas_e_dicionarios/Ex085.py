print('O sistema pedirá 7 numeros a serem digitados para realizar uma análise!')
numeros = []
pares = []
impares = []
numeros.append(pares)
numeros.append(impares)
for numeracao in range(1,8):
    numero = int(input(f'Digite o {numeracao}º número: '))
    if numero % 2 == 0:
        pares.append(numero)
    else:
        impares.append(numero)
print(f'A lista de pares é {pares}.')
print(f'A lista de ímpares é {impares}.')
print(f'A lista universal é {numeros}.')