import random
from time import sleep
print('Vamos jogar jokenpô!(pedra, papel e tesoura)')
print('\033[7;37mPedra.\033[m')
print('\033[7;38mPapel.\033[m')
print('\033[7;30mTesoura.\033[m')
player = str(input('Digite a ferramenta que você irá usar: ')).capitalize().strip()
memoria = ['Pedra', 'Papel', 'Tesoura']
computador = random.choice(memoria)
print('JO')
sleep(0.4)
print('KEN')
sleep(0.4)
print('PÔ!')
sleep(0.4)
if player == computador:
    print('Você escolheu {} e o computador, {}. Houve empate!'.format(player, computador))
elif player == 'Pedra' and computador == 'Papel':
    print('Você escolheu {} e o computador, {}. O computador venceu!'.format(player, computador))
elif player == 'Pedra' and computador == 'Tesoura':
    print('Você escolheu {} e o computador, {}. Você venceu!'.format(player, computador))
elif player == 'Papel' and computador == 'Tesoura':
    print('Você escolheu {} e o computador, {}. O computador venceu!'.format(player, computador))
elif player == 'Papel' and computador == 'Pedra':
    print('Você escolheu {} e o computador, {}. Você venceu!'.format(player, computador))
elif player == 'Tesoura' and computador == 'Pedra':
    print('Você escolheu {} e o computador, {}. O computador venceu!'.format(player, computador))
elif player == 'Tesoura' and computador == 'Papel':
    print('Você escolheu {} e o computador, {}. Você venceu!'.format(player, computador))
else:
    print('Ferramenta inválida! Reinicie o script e insira novamente.')
print('----FIM----')