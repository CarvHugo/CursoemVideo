print('O sistema pedirá vários números para realizar uma análise!')
lista = []
pares = []
impares = []
resposta = 'S'

while resposta == 'S':
    numero = int(input('Digite um número inteiro: '))
    lista.append(numero)
    resposta = str(input('Deseja continuar?(S/N): ')).strip().upper()[0]
    while resposta not in ('S','N'):
        resposta = str(input('Não entendi bem. Digite novamente a sua resposta(S/N): ')).strip().upper()[0]
    if resposta == 'N':
        break
for numeros in lista:
    if numeros % 2 == 0:
        pares.append(numeros)
    else:
        impares.append(numeros)
print(f'Os números digitados foram {lista}.')
print(f'Os números pares da lista acima são {pares}.')
print(f'Os números ímpares da lista acima são {impares}.')