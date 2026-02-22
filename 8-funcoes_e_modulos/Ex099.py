from time import sleep
def maior(*numeros):
    if not numeros:
        maioral = 0
    else:
        maioral = numeros[0]
    print('=-' * 40)
    print('Analisando os valores passados...')
    for numero in numeros:
        sleep(0.4)
        print(numero, end=' ')
        if maioral < numero:
            maioral = numero
    sleep(0.4)
    print(f'Foram informados {len(numeros)} valores ao todo.')
    print(f'O maior valor informado foi {maioral}.')


maior(2,9,4,5,7,1)
maior(4,7,0)
maior(1,2)
maior(6)
maior()