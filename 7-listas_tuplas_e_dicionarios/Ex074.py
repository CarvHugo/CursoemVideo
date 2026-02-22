print('O sistema irá sortear cinco números para colocá-los em uma tupla:')
from random import randint
a = (randint(1,10),)
b = (randint(1,10),)
c = (randint(1,10),)
d = (randint(1,10),)
e = (randint(1,10),)
tupla = (a + b + c + d + e)

maior = tupla[0]
menor = tupla[0]

print(tupla)

for numero in tupla:
        if numero > maior:
            maior = numero
        if numero < menor:
            menor = numero
print(f'O maior valor gerado na tupla é {maior}, enquanto o menor é {menor}.')