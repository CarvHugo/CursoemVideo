print('Digite o nome do aluno e sua média para verificar se foi aprovado ou reprovado!')
dados = dict()

dados['Nome'] = str(input('Aluno: ')).title()
dados['Média'] = float(input(f'Qual a média de {dados["Nome"]}? '))

print(f'O nome é {dados["Nome"]}.')
print(f'A média é {dados["Média"]}.')

if dados['Média'] >= 7:
    print(f'{dados["Nome"]} está aprovado(a)!')
elif 5 <= dados['Média'] < 7:
    print(f'{dados["Nome"]} está de recuperação!')
else:
    print(f'{dados["Nome"]} está reprovado(a)!')