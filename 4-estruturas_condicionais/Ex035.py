l1 = int(input('\033[34mO sistema, com base no comprimento das arestas, irá descobrir se é possível formar um triângulo. Digite a primeira aresta: '))
l2 = int(input('\033[34mDigite a segunda aresta: '))
l3 = int(input('\33[34mPor fim, digite última aresta: '))
if l1 + l2 > l3 and l2 + l3 > l1 and l1 + l3 > l2:
    print('\033[32mÉ perfeitamente possível formar um triângulo com esses comprimentos!')
else:
    print('\033[31mÉ impossível formar um triângulo com esses comprimentos!')
