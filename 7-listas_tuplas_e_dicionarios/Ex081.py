lista = []
print('O programa pedirá uma série de números a serem digitados para serem acrescentados em uma sequência crescente!')
resposta = 'S'
while resposta == 'S':
    numero = int(input('Digite um número inteiro a ser acrescentado: '))
    lista.append(numero)
    resposta = str(input('Deseja continuar?(S/N): ')).upper()[0]
    while resposta not in ('S','N'):
        resposta = str(input('Não entendi bem. Digite novamente(S/N): ')).upper()[0]
    if resposta == 'N':
        break
lista.sort(reverse=True)
print(lista)
if 5 in lista:
    print(f'O número 5 está na lista e ocupa o índex {lista.index(5)}.')
else:
    print('O número 5 não se encontra nesta lista!')
print(f'Foram digitados {len(lista)} número(s)!')