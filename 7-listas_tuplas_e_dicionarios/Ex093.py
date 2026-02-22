nome = str(input('Digite o nome do jogador: '))
partidas = int(input(f'Quantas partidas {nome} jogou? '))

pontos = list()

for jogo in range(1, partidas+1):
    gols = int(input(f'Quantos gols na partida {jogo}? '))
    pontos.append(gols)
print('=-' * 30)
dicionario = dict()
dicionario['nome'] = nome
dicionario['gols'] = pontos
dicionario['total'] = sum(pontos)
for chave, valor in dicionario.items():
    print(f'O campo {chave} tem o valor {valor}.')
print('=-' * 30)
print(f'O jogador {nome} jogou {partidas} partidas!')
for partida, pontuacao in enumerate(pontos):
    print(f'Na partida {partida}, fez {pontuacao} gol(s).')
print(f'Foi um total de {sum(pontos)} gol(s).')
