from random import randint
vitorias = 0
print('=-' * 14)
print('Vamos jogar PAR ou ÍMPAR!')
while True:
    print('=-' * 14)
    valor = int(input('Digite um valor: '))
    par_ou_impar = input('Par ou ímpar? [P/I] ').strip().upper()[0]
    valor_computador = randint(0,10)
    total = valor + valor_computador
    atributo = total % 2
    print('-' * 45)
    print(f'Você jogou {valor} e o computador {valor_computador}. O total deu {total}')
    print('-' * 45)
    if par_ou_impar == 'P' and atributo == 0 or par_ou_impar == 'I' and atributo != 0:
        print('Você VENCEU!')
        vitorias += 1
        print('Vamos jogar novamente...')
    elif par_ou_impar == 'P' and atributo != 0 or par_ou_impar == 'I' and atributo == 0:
        print('Você PERDEU!')
        print(f'Você venceu um total de {vitorias} rodada(s)!')
        break