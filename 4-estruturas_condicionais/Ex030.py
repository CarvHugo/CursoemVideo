numero = int(input('Digite um número qualquer e o sistema verificará se ele é par ou ímpar: '))
if numero % 2 == 0:
    print('O número {} é par!'.format(numero))
else:
    print('O número {} é ímpar!'.format(numero))