from datetime import date
print('Verificador da maioridade!')
hoje = date.today().year
maiores = 0
menores = 0
print('Digite o ano de nascimento de sete pessoas e o sistema verificará se elas já são maior de idade.')
for c in range(0,7):
    ano = int(input(''))
    idade = hoje - ano
    if idade >= 18:
        idade = 1
        maiores += idade
    elif ano > hoje:
        print('Data de nascimento inválida! Ultrapassa a data atual.')
    elif idade < 18:
        idade = 1
        menores += idade
print('{} pessoas não possuem maioridade!'.format(menores))
print('{} pessoas possuem maioridade!'.format(maiores))
