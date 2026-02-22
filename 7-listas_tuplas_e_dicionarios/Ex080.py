lista = []
print('O sistema pedirá 5 números para organizar em uma lista!')
for contador in range(1,6):
    numero = int(input(f'Digite o {contador}º número: '))
    if contador == 1 or numero > lista[-1]:
        lista.append(numero)
        print(f'O número {numero} foi adicionado ao final da lista!')
    else:
        posicao = 0
        while posicao < len(lista):
            if numero <= lista[posicao]:
                lista.insert(posicao, numero)
                print(f'O número {numero} foi adicionado à posição {posicao}.')
                break
            posicao += 1
print(lista)