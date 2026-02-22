from random import randint
from time import sleep
def sorteia():
    """
    A função irá sortear 5 números de 1 a 100 para adicioná-los em uma lista.
    :return: Retorna os valores adiciondos na lista.
    """

    numeros = []
    for _ in range(0,5):
        numeros.append(randint(1,100))
    return numeros
sorteia()

def somapar(lista):
    """
    Esta função é utilizada em conjunto com a função sorteia(), para identificar os números pares sorteados e
    somá-los.
    :param lista: Uma lista ou tupla com números a serem analisadas.
    :return: retorna a soma de todos os números pares desta lista/tupla.
    """
    soma = 0
    for numero in lista:
        if numero % 2 == 0:
            soma += numero
    return soma

print('Os números sorteados foram:', end=' ')
nums = sorteia()

for elemento in nums:
    sleep(0.5)
    print(elemento, end=' ')

print(f'\nA soma dos números pares de {nums} é {somapar(nums)}')