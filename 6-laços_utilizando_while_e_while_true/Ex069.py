print('O sistema irá cadastrar a idade e sexo das pessoas')
pessoas = 0
resposta = 'S'
maiores = 0
mulheres_novas = 0
homens = 0
while True:
    if resposta == 'S':
        pessoas += 1
        idade = int(input(f'Digite a idade da pessoa nº {pessoas}: '))
        sexo = str(input(f'Digite o sexo da pessoa nº {pessoas}: ')).upper()[0]
        if sexo == 'M':
            homens += 1
        if idade < 20 and sexo == 'F':
            mulheres_novas += 1
        if idade > 18:
            maiores += 1
        resposta = str(input('Deseja continuar?(S/N): ')).upper()[0]
        if resposta == 'N':
            break
print(f'Temos um total de {maiores} pessoas maiores de idade.')
print(f'Temos um total de {mulheres_novas} mulheres menores de 20 anos.')
print(f'Temos um total de {homens} homens no cadastro.')