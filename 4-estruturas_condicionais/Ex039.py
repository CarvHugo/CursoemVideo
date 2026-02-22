from datetime import date
ano = (int(input('Digite o seu ano de nascimento e o sistema dirá se você está em dia com suas obrigações militares: ')))
idade = (date.today().year - ano)
alist = -(idade - 18)
obg = -alist
if ano > date.today().year:
    print('Erro! Ano digitado ultrapassa a data presente.')
elif idade < 18:
    print('Falta(m) {} ano(s) para você se apresentar em uma junta militar.'.format(alist))
    print('Você se alistará no ano de {}.'.format(date.today().year - obg))
elif idade == 18:
    print('É necessário que você se apresente em uma junta militar o quanto antes!')
else:
    print('Você está com suas obrigações militares em dia há {} ano(s).'.format(obg))
    print('Você se alistou no ano de {}.'.format(date.today().year - obg))