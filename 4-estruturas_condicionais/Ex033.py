n1 = int(input('Digite um número inteiro qualquer: '))
n2 = int(input('Digite outro número inteiro: '))
n3 = int(input('Digite o último número inteiro: '))
menor = n1
if n2 < n1 and n2 < n3:
    menor = n2
if n3 < n1 and n3 < n2:
    menor = n3
maior = n1
if n2 > n1 and n2 > n3:
    maior = n2
if n3 > n1 and n3 > n2:
    maior = n3
print('O menor número é {}.'.format(menor))
print('O maior número é {}.'.format(maior))
