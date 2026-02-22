import random
alunos = []
print('Um dos alunos vai ser sorteado para apagar o quadro do professor!')
n1 = input('Um dentre quatro nomes será selecionado. Digite o primeiro: ')
n2 = input('Digite o segundo nome: ')
n3 = input('Digite o terceiro nome: ')
n4 = input('Digite o quarto e último nome: ')
alunos.append(n1)
alunos.append(n2)
alunos.append(n3)
alunos.append(n4)
print('O aluno sorteado foi:', random.choice(alunos))
