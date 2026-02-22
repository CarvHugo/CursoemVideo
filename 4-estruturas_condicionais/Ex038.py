n1 = int(input('O sistema irá comparar dois números inteiros quaisquer. Digite o primeiro número: '))
n2 = int(input('Digite o segundo número: '))
if n2 > n1:
    print('O maior número digitado foi {}'.format(n2))
elif n2 == n1:
    print('Os números digitados possuem o mesmo valor!')
else:
    print('O maior número digitado foi {}'.format(n1))