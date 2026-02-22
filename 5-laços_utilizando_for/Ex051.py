print('O sistema irá montar uma P.A.')
n1 = int(input('Digite o primeiro termo desta P.A: '))
r = int(input('Digite agora a razão desta P.A: '))
print('Mostrando agora os 10 primeiros termos dessa P.A:')
for p in range(n1, n1+10*r, r):
    print(p, end=' -> ')
print('FIM')