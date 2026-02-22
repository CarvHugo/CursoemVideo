print('Os números digitados no sistema irão ser somados e contados, com exceção do número 999.')
numero = soma = contador = 0
while True:
    n = int(input('Digite um número. Digite 999 para parar: '))
    if n != 999:
        soma += n
        contador += 1
    else:
        break
print(f'O total de números digitados foi {contador} e a soma entre eles é {soma}.')