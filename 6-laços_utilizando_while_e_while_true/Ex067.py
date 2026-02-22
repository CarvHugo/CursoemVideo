multiplicador = 1
tabuada = 1
while tabuada > 0:
    tabuada = int(input('Digite um número inteiro para ver a sua tabuada ou insira um número inteiro negativo para encerrar o programa: '))
    while True:
        if tabuada >= 0:
            print(f'{tabuada} x {multiplicador} = {tabuada * multiplicador}')
            multiplicador += 1
            if multiplicador == 11:
                multiplicador = 1
                break
        else:
            break
print('Programa encerrado!')