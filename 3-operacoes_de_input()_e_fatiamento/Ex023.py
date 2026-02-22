lista1 = ['0','0','0']
lista2 = ['0','0']
lista3 = ['0']

numero = int(input('Digite um número de 0 a 9999 e veja informações sobre ele: '))
if numero > 9999 or numero < 0:
    print('Número fora do alcance! Reinicie o script.')
else:
    num = str(numero)
    if len(num) == 1:
        lista1.append(num)
        print('O número digitado foi: {}'.format(num))
        print('Unidade: {}'.format(lista1[3]))
        print('Dezena: {}'.format(lista1[2]))
        print('Centena: {}'.format(lista1[1]))
        print('Milhar: {}'.format(lista1[0]))
    if len(num) == 2:
        lista2.append(num[0])
        lista2.append(num[1])
        print('O número digitado foi: {}'.format(num))
        print('Unidade: {}'.format(lista2[3]))
        print('Dezena: {}'.format(lista2[2]))
        print('Centena: {}'.format(lista2[1]))
        print('Milhar: {}'.format(lista2[0]))
    if len(num) == 3:
        lista3.append(num[0])
        lista3.append(num[1])
        lista3.append(num[2])
        print('O número digitado foi: {}'.format(num))
        print('Unidade: {}'.format(lista3[3]))
        print('Dezena: {}'.format(lista3[2]))
        print('Centena: {}'.format(lista3[1]))
        print('Milhar: {}'.format(lista3[0]))
    if len(num) == 4:
        print('O número digitado foi: {}'.format(num))
        print('Unidade: {}'.format(num[3]))
        print('Dezena: {}'.format(num[2]))
        print('Centena: {}'.format(num[1]))
        print('Milhar: {}'.format(num[0]))