print('\033[34mCalculadora de triângulos! Digite as arestas e o sistema dirá se é um triângulo possível e seu tipo')
l1 = float(input('\033[33mDigite o comprimento da primeira aresta em metros: '))
l2 = float(input('mDigite o comprimento da segunda aresta em metros: '))
l3 = float(input('Digite o comprimento da terceira aresta em metros: \033[m'))
if l1 + l2 > l3 and l2 + l3 > l1 and l3 + l1 > l2:
    print('\033[36mCom base nos comprimentos de aresta, é perfeitamente possível formar este triângulo.\033[m')
    if l1 == l2 == l3:
        print('\033[35mEste é um triângulo do tipo equilátero!')
    elif l1 == l2 or l1 == l3 or l2 == l3:
        print('\033[35mEste é um triângulo do tipo isósceles!')
    else:
        print('\033[35mEste é um triângulo do tipo escaleno!\033[m')
else:
    print('\033[31mÉ impossível criar um triângulo com esses comprimentos de aresta!\033[m')