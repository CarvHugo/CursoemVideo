n1 = float(input('O sistema irá calcular a média das duas notas de um aluno. Digite a primeira nota: '))
n2 = float(input('Digite a segunda nota: '))
media = (n1 + n2)/2
print('A média calculada é: ({} + {})/2 = {:.1f}.'.format(n1, n2, media))
if media < 5:
    print('O aluno está reprovado!')
elif media == 5 or 5 < media < 7:
    print('O aluno está em recuperação!')
else:
    print('O aluno foi aprovado!')
