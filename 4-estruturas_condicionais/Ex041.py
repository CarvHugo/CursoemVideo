from datetime import date
ano = int(input('Cadastro de atletas da Confederação Nacional de Natação. Digite o ano de nascimento e o sistema verificará a categoria a qual o atleta irá concorrer: '))
idade = (date.today().year - ano)
if idade <= 9:
    print('O atleta concorrerá na categoria mirim!')
elif 10 <= idade < 15:
    print('O atleta concorrerá na categoria infantil!')
elif 15 <= idade < 20:
    print('O atleta concorerrá na categoria júnior!')
elif idade == 20:
    print('O atleta concorrerá na categoria sênior!')
else:
    print('O atleta concorrerá na categoria master!')

