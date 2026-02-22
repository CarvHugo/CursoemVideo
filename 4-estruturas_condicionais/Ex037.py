numero = int(input('Digite um número inteiro: '))
print('Escolha uma das bases para conversão:\n[ 1 ] Binário\n[ 2 ] Octal\n[ 3 ] Hexadecimal')
conv = int(input(''))
if conv != 1 and conv != 2 and conv != 3:
    print('Valor inválido! Reinicie o script e escolha um número de conversão válido.')
elif conv == 1:
    print('O número {} convertido em binário é igual a {}.'.format(numero, bin(numero)[2:]))
elif conv == 2:
    print('O número {} convertido em Octal é igual a {}.'.format(numero, oct(numero)[2:]))
else:
    print('O número {} convertido em Hexadecimal é igual a {}.'.format(numero, hex(numero)[2:]))
