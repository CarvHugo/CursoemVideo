from time import sleep
from random import shuffle
cartela = list(range(1,61))
jogo = []
rodada = 0
mega = 'JOGUE NA MEGA SENA!'
print('-' * 32)
print(f'{mega:^32}')
print('-' * 32)
numero = int(input('Digite o número de jogos que deseja efetuar: '))
for numeros in range(1, numero+1):
    shuffle(cartela)
    for valores in cartela:
        jogo.append(valores)
        if len(jogo) == 6:
            rodada += 1
            print(f'Jogo {rodada}: {jogo}')
            if rodada != numero:
                sleep(1)
                jogo.clear()
                break
            else:
                jogo.clear()
                break
boa = 'BOA SORTE!'
print(f'|<{boa:-^28}>|')