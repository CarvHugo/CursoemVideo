matriz = []
pares = []
terceira_coluna = []
maiorl2 = []
maior = 0

for numeros in range(0,3):
    numero = int(input(f'Digite o número que ocupará a posição (0,{numeros}): '))
    matriz.append(numero)
    if numero % 2 == 0:
        pares.append(numero)
    if numeros == 2:
        terceira_coluna.append(numero)

for numeros in range(0,3):
    numero = int(input(f'Digite o número que ocupará a posição (1,{numeros}): '))
    matriz.append(numero)
    if numero % 2 == 0:
        pares.append(numero)
    if numeros == 2:
        terceira_coluna.append(numero)
    if numero > maior:
        maior = numero
    if numeros == 2:
        maiorl2.append(maior)

for numeros in range(0,3):
    numero = int(input(f'Digite o número que ocupará a posição (2, {numeros}): '))
    matriz.append(numero)
    if numero % 2 == 0:
        pares.append(numero)
    if numeros == 2:
        terceira_coluna.append(numero)

for numeros in range(0,9):
    print(f'[ {matriz[numeros]} ]', end=' ')
    if numeros == 2 or numeros == 5 or numeros == 8:
        print('\n')

print(f'Os números pares são {pares}.')
print(f'A soma dos números da terceira coluna é {sum(terceira_coluna)}.')
print(f'O maior número da linha 2 é {maiorl2[0]}.')