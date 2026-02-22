#Solução sem utilizar o max() e min()
maior = 0
menor = 0
print('Digite o peso de cinco pessoas em kg e o sistema retornará o maior e o menor peso.')
for p in range(0,5):
    peso = float(input(''))
    if p == 0:
        maior = peso
        menor = peso
    else:
        if peso > maior:
            maior = peso
        if peso < menor:
            menor = peso
print('O maior peso registrado é de {}Kg e o menor é de {}Kg.'.format(maior, menor))