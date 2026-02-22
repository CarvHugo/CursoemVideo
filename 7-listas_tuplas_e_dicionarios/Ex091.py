from random import randint
from time import sleep
from operator import itemgetter

primeiro_numero = randint(1,6)
segundo_numero = randint(1,6)
terceiro_numero = randint(1,6)
quarto_numero = randint(1,6)

dicionario = dict()

dicionario['Jogador1'] = primeiro_numero
dicionario['Jogador2'] = segundo_numero
dicionario['Jogador3'] = terceiro_numero
dicionario['Jogador4'] = quarto_numero

for chaves, valores in dicionario.items():
    print(f'O {chaves} tirou {valores}')
    sleep(1)

ranking = dict(sorted(dicionario.items(), key=itemgetter(1), reverse=True))
colocacao_ranking = 0

print('-=' * 30)

for chaves, valores in ranking.items():
    colocacao_ranking += 1
    print(f'{colocacao_ranking}º lugar: {chaves}, que tirou {valores} no dado.')
    sleep(1)