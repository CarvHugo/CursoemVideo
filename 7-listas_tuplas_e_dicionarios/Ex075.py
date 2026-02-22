print('O sistema irá pedir 4 números inteiros qualquer para realizar uma análise!')
tupla = ()
pares = ()
for valor in range(1,5):
    numero = int(input(f'Digite o {valor}º número: '))
    tupla += (numero,)
if 9 in tupla:
    print(f'O número 9 ocupa o(s) lugar(es): ', end='')
    for pos, numeros in enumerate(tupla):
        if numeros == 9:
            print(f'{pos}', end='...')
else:
    print('Não há 9 na tupla!')
if 3 in tupla:
    print('\nO número 3 ocupa o(s) lugar(es): ', end='')
    for pos, numeros in enumerate(tupla):
        if numeros == 3:
            print(f'{pos}', end='...')
else:
    print('Não há 3 na tupla!')
for numeros in tupla:
    if numeros % 2 == 0:
        pares += (numeros,)
if pares == ():
    print('\nNão há números pares nesta tupla!')
else:
    print(f'\nOs números pares desta tupla são {pares}.')