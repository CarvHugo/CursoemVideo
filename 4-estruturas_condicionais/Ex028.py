import random
from time import sleep
lista = [0, 1, 2 ,3, 4, 5]
resultado = random.choice(lista) #ou randint(0, 5)
num = int(input('jogo da adivinhação: O sistema pensou em um número de 0 a 5! Digite um número e veja se você acertou qual ele havia pensado: '))
print('Processando...')
sleep(3)
if num == resultado:
    print('Parabéns! O número pensado foi {} e você adivinhou.'.format(resultado))
else:
    print('Você errou! O número pensado foi {}.'.format(resultado))
print('----FIM----')