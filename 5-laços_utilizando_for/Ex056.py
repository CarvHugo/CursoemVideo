idades = []
mulheres_novas = 0
idade_velho = 0
nome_velho = ''

print('Analisador completo! Preencha as informações dos quatro participantes.')
for c in range(1,5):
    print(f'------ {c}ª pessoa ------')
    nome = str(input('Nome: ')).capitalize()
    idade = int(input('Idade: '))
    idades.append(idade)
    sexo = str(input('Sexo[F/M]: ')).strip().upper()
    if sexo == 'F' and idade < 20:
        mulheres_novas += 1
    if sexo == 'M' and idade >= idade_velho:
        idade_velho = idade
        nome_velho = nome
print(f'A média de idade do grupo é: {sum(idades)/4}')
if idade_velho == 0:
    print('Não foram cadastrados homens para realizar o balanço!')
else:
    print(f'O homem mais velho tem {idade_velho} anos e se chama {nome_velho}')
if mulheres_novas >= 1:
    print(f'O total é de {mulheres_novas} mulher(es) com menos de 20 anos.')
elif mulheres_novas == 0:
    print(f'Ao todo, não há mulheres com menos de 20 anos.')