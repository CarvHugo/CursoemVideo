resposta = 'S'
soma = 0
dicionario = dict()
lista_pessoas = list()
mulheres = list()
acima_da_media = list()
while resposta == 'S':
    nome = str(input('Nome: ')).title()
    sexo = str(input('Sexo [M/F]: ')).upper()
    while sexo not in ('M','F'):
        sexo = str(input('Erro! Digite "M" ou "F" para comunicar o sexo: ')).upper()
    idade = int(input('Idade: '))
    dicionario['nome'] = nome
    dicionario['sexo'] = sexo
    dicionario['idade'] = idade
    soma += dicionario['idade']
    if sexo == 'F':
        mulheres.append(dicionario['nome'])
    lista_pessoas.append(dicionario.copy())
    resposta = str(input('Deseja continuar? [S/N] ')).upper()
    while resposta not in ('S','N'):
        resposta = str(input('Não entendi! Responda com "S" ou "N": ')).upper()
media = soma/len(lista_pessoas)
print(lista_pessoas)
print(f'A) Ao todo temos {len(lista_pessoas)} pessoa(s) cadastrada(s)! ')
print(f'B) A média de idade é de {media}.')
print(f'C) A lista com todas as mulheres é: {mulheres}')
print(f'D) A lista das pessoas que estão acima da média de idade: ', end='')
for pessoa in lista_pessoas:
    if pessoa['idade'] > media:
        acima_da_media.append(pessoa['nome'])
print(acima_da_media, end=' ')