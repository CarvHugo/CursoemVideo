numeros = []
numero = 1
print('O programa requisitará vários números inteiros a serem adicionados em uma lista. Não serão admitidas repetições!')
while True:
    if numero == 0:
        break
    numero = int(input('Digite um número ou 0 para parar: '))
    if numero not in numeros and numero != 0:
        numeros.append(numero)
        if numero == 0:
            break
    else:
        while numero in numeros:
            numero = int(input('Número já digitado! Digite um número diferente ou 0 para parar: '))
            if numero not in numeros and numero != 0:
                numeros.append(numero)
                break
            if numero == 0:
                break
print(f'A lista gerada, por ordem de digitação foi: {numeros}.')
print(f'A lista gerada em ordem crescente foi: {sorted(numeros)}')