print('Calculadora de números!')
numero = 0
contador = 0
soma = 0
while numero != 999:
    numero = int(input('Digite um número para a contagem. Para parar, digite 999: '))
    if numero != 999:
        contador += 1
        soma += numero
    else:
        print(f'A soma dos números digitados é {soma}.')
        print(f'O total de números digitados foi {contador}.')
        print('Fim!')