numero = int(input('Digite um número inteiro qualquer e será mostrado o número de termos equivalentes da sequência de Fibonacci: '))
contador = 0
primeiro = 0
segundo = 1
if numero < 1:
    print('Número nulo. A sequência não será mostrada')
else:
    if numero > 1:
        print('0 1', end=' ')
    elif numero == 1:
        print('0', end='')
    numero -= 2 #É subtraído após verificar se este valor é > 1 ou == 1 para que mostre o sequenciamento correto.
    while contador < numero:
        proximo = primeiro + segundo
        print(proximo, end=' ')
        primeiro = segundo
        segundo = proximo
        contador += 1