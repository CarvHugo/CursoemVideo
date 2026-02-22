from time import sleep
def ajuda(funcao):
    return help(funcao)


while True:
    print('\033[42m~' * len('Sistema de ajuda PyHELP'))
    print('Sistema de ajuda PyHELP')
    print('~' * len('Sistema de ajuda PyHELP'))
    comando = input('\033[mDigite a função ou biblioteca desejada: ')
    if comando == 'fim':
        print('\033[41m~' * len('Até logo!'))
        print('Até logo!')
        print('~' * len('Até logo!'))
        sleep(1.5)
        break
    else:
        print('\033[44m~' * len(f'Acessando manual do comando {comando}...'))
        print(f'Acessando manual do comando {comando}...')
        print('~' * len(f'Acessando manual do comando {comando}...'))
        sleep(1.5)
        print('\033[30;7m')
        ajuda(comando)
        print('\033[m')
        sleep(1.5)