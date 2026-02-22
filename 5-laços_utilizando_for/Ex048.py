print('O sistema irá mostrar a quantidades de números múltiplos de 3 e ímpares existem entre 1 e 500!')
s = 0
cont = 0
for c in range(1, 501):
    if c % 3 == 0 and c % 2 != 0:
        print(c, end=' ')
        s += c
        cont += 1
print('\nA soma de todos os múltiplos de 3 e ímpares de 1 a 500 é {}.'.format(s))
print('Ao todo, existem {} números com essas características no intervalo delimitado!'.format(cont))
