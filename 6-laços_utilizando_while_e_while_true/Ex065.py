print('O programa irá ler diversos números inteiros, mostrar a média deles e apresentar o maior e menor valores digitados!')
soma = contador = 0
resposta = 'S'
maior = 0
menor = 0
while resposta == 'S':
    numero = int(input('Digite um número: '))
    soma += numero
    contador += 1
    if contador == 1:
        maior = menor = numero
    else:
        if numero > maior:
            maior = numero
        if numero < menor:
            menor = numero
    while True:
        resposta = str(input('Deseja continuar?(S/N): ')).upper()[0]
        if resposta in ('S', 'N'):
            break
        print('Resposta inválida! Digite apenas "S" ou "N".')
print(f'A média de todos os números digitados é: {soma/contador}')
print(f'O maior número digitado foi: {maior}')
print(f'O menor número digitado foi: {menor}')