from math import trunc
numero = float(input('Digite um número real com casas decimais e o programa mostrará a você apenas a parte inteira dele: '))
inteiro = trunc(numero)
print('A parte inteira de {} é {}'.format(numero, inteiro))