numero = int(input('Digite um número inteiro e veja seu fatorial: '))
resultado = 1

print(f'{numero}! = ', end='')
for c in range(numero, 0, -1):
    resultado *= c
    if c > 1:
        print(f'{c} x ', end='')
    else:
        print(f'{c} = {resultado}')
