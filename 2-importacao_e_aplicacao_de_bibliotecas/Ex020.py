import random
alunos = []
print('Agora o professor irá sortear a ordem de apresentação dos trabalhos realizados pelos alunos!')
a1 = input('Digite o nome do primeiro aluno: ')
a2 = input('Digite o nome do segundo aluno: ')
a3 = input('Digite o nome do terceiro aluno: ')
a4 = input('Digite o nome do quarto aluno: ')
alunos.append(a1)
alunos.append(a2)
alunos.append(a3)
alunos.append(a4)
random.shuffle(alunos)
print('A ordem de apresentação será: ', alunos)