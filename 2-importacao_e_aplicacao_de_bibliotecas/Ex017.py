print('Calculadora de triângulos retângulos. Vamos descobrir a hipotenusa com base nos catetos')
cato = float(input('Digite o comprimento do cateto oposto: '))
cata = float(input('Digite o comprimento do cateto adjacente: '))
from math import hypot
print('A hipotenusa do triângulo retângulo de catetos {} e {} vale {}.'.format(cato, cata, hypot(cato, cata)))
