#A contagem de números pares de 1 até 50:

for c in range(1, 51,):
    print('.', end='')
    if c % 2 == 0:
        print(c, end=' ')
print('Fim!')

for c in range(2, 51, 2): #----> Gasta menos processamento do sistema!
    print('.', end='')
    print(c, end=' ')
print('Fim!')

#O número de pontos vistos representa quantas vezes o laço é feito! Ele é feito mais vezes do que podemos perceber.