print('O sistema requisitará cinco números inteiros para a sua lista!')
lista = []
for valores in range(1,6):
    numero = int(input(f'{valores}º valor: '))
    lista.append(numero)
print(f'Os valores digitados foram: {lista}')

maior = lista[0]
menor = lista[0]

for numeros in lista:
    if numeros > maior:
        maior = numeros
    if numeros < menor:
        menor = numeros
print(f'O maior número é {maior}, no(s) índice(s): ', end='')
for pos, elementos in enumerate(lista):
    if elementos == maior:
        print(f'{pos}...', end='')
print(f'\nO menor número é {menor}, no(s) índice(s): ', end='')
for pos, elementos in enumerate(lista):
    if elementos == menor:
        print(f'{pos}...', end='')