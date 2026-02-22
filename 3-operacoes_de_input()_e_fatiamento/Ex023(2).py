numero = int(input('Digite um número de 0 a 9999 e veja informações sobre ele: '))
if numero > 9999 or numero < 0:
    print('Número inválido! Reinicie o script e digite outro número.')
else:
    u = numero // 1 % 10                #unidade
    d = numero // 10 % 10               #dezena
    c = numero // 100 % 10              #centena
    m = numero // 1000 % 10             #milhar
    print('A unidade é: {}'.format(u))
    print('A dezena é: {}'.format(d))
    print('A centena é: {}'.format(c))
    print('O milhar é: {}'.format(m))
