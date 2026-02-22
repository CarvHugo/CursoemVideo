from time import sleep
n1 = 0
n2 = 0
opcao = 0

print('O programa irá ler dois números e realizar operações matemáticas com eles!')
while opcao != 5:
    n1 = int(input('Digite o primeiro número desejado: '))
    n2 = int(input('Digite o segundo número desejado: '))
    print('[ 1 ] Somar\n[ 2 ] Multiplicar\n[ 3 ] Maior\n[ 4 ] Novos números\n[ 5 ] Sair')
    opcao = int(input(''))
    if opcao == 1:
        print(f'A soma dos números {n1} e {n2} é {n1+n2}.')
    elif opcao == 2:
        print(f'A multiplicação de {n1} por {n2} é {n1*n2}.')
    elif opcao == 3:
        maior = n1
        if n2 > n1:
            maior = n2
        print(f'O maior número entre {n1} e {n2} é {maior}.')
    elif opcao == 4:
        print('Reiniciando os números...')
        sleep(2)
    elif opcao == 5:
        print('Saindo...')
        sleep(2)
    elif opcao > 5 or opcao < 1:
        print('Número inválido! O programa está reiniciando para você possa recomeçar as operações...')
        sleep(2)
print('Programa finalizado!')