from random import *
computador = randint(1,10)
jogador = 0
tentativas = 0

print('O computador pensou em um número de 1 a 10 e cabe ao jogador advinhá-lo.')
while jogador != computador:
    jogador = int(input('Digite o número pensado pelo computador: '))
    tentativas += 1
    if jogador < computador:
        print('Errado! Tente um número maior!')
    elif jogador > computador:
        print('Errado! Tente um número menor!')
print(f'Parabéns! O número pensado foi {computador} e você advinhou ele em {tentativas} tentativas!')