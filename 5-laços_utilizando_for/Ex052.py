numero = int(input('Digite um número inteiro qualquer e o sistema dirá se ele é primo ou não: '))
divisores = 0
for c in range(1,numero+1):
    if numero % c == 0:
        divisores += 1
        print('\033[34m', end=' ')
    else:
        print('\033[m', end=' ')
    print(c, end=' ')
if divisores == 2:
    print(f'\n\033[33mO número {numero} possui {divisores} divisores, então é primo!\033[m')
else:
    print(f'\n\033[33mO número {numero} possui {divisores} divisores, logo não é primo!\033[m')