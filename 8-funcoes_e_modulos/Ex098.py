from time import sleep
def contador(inicio, fim, parametro):
    if inicio < fim:
        if parametro == 0:
            parametro = 1
        print(f'Contagem de {inicio} até {fim}, de {parametro} em {parametro}.')
        for contagem in range(inicio, (fim + 1), parametro):
            print(contagem, end=' ')
            sleep(0.4)
        print('Fim!')
        print('-=' * 35)
    elif inicio > fim:
        if parametro == 0:
            parametro = -1
        elif parametro > 0:
            parametro *= -1
        print(f'Contagem de {inicio} até {fim}, de {parametro} em {parametro}.')
        for contagem in range(inicio, (fim + -1), parametro):
            print(contagem, end=' ')
            sleep(0.4)
        print('Fim!')
        print('-=' * 35)


contador(1,10,1)
contador(10,0,2)
print('Agora é a sua vez de personalizar a contagem!')
ini = int(input('Início: '))
final = int(input('Fim: '))
para = int(input('Parâmetro: '))
contador(ini, final, para)
