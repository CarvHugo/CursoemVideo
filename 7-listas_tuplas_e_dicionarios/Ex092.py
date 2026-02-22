from datetime import date
#Calculadora de aposentadoria(valores puramente arbitrários)
hoje = date.today().year
dados = dict()
nome = str(input('Nome: ')).title()
dados['nome'] = nome
niver = int(input('Ano de nascimento: '))
dados['ano do nascimento'] = niver
ctps = int(input('Carteira de trabalho(digite 0 se não tiver): '))
contratacao = 0
if ctps != 0:
    dados['documento ctps'] = ctps
    contratacao = int(input('Ano de contratação: '))
    dados['ano da contratação'] = contratacao
    salario = float(input('Salário: R$'))
    dados['salário'] = salario

contribuicao = hoje - contratacao
anos_restantes = 60 - contribuicao
if ctps != 0:
    dados['tempo a contribuir em anos'] = anos_restantes
print(dados)
for chaves, valores in dados.items():
    print(f'O {chaves} é {valores}.')