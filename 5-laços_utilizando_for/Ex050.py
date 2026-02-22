print('Digite 6 números inteiros e veja a soma dos números pares na tela!')
soma = 0
for c in range(0, 6):
    n = int(input(''))
    if n % 2 == 0:
        soma += n
print('A soma dos números pares digitados foi {}.'.format(soma))