matriz = []
print('O programa perguntará por números a serem adicionados em uma matriz 3x3!')
for numeros in range(0,3):
    numero = int(input(f'Digite um número para a posição [0, {numeros}]: '))
    matriz.append(numero)

for numeros in range(0,3):
    numero2 = int(input(f'Digite um número para a posição [1, {numeros}]: '))
    matriz.append(numero2)

for numeros in range(0,3):
    numero3 = int(input(f'Digite um número para a posição [2, {numeros}]: '))
    matriz.append(numero3)

for indice in range(0,9):
    print(f'[ {matriz[indice]} ]', end=' ')
    if indice == 2 or indice == 5 or indice == 8:
        print(f'\n')
