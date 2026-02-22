#Este código irá mostrar os dicionários com as informações dos jogadores
jogadores = list()
jogador = dict()
gols = list()

resposta = 'S'
while resposta == 'S':
    nome = str(input('Nome do jogador: ')).title()
    partidas = int(input(f'Quantas partidas {nome} jogou? ' ))

    jogador['nome'] = nome

    for numeral in range(1, partidas+1):
        gol = int(input(f'Quantos gols na {numeral}º partida? '))
        gols.append(gol)

    jogador['gols'] = gols[:]
    jogador['total'] = sum(gols)
    jogadores.append(jogador.copy())
    gols.clear()

    resposta = str(input('Deseja continuar? [S/N] ')).upper()
    while resposta not in ('S', 'N'):
        resposta = str(input('Não entendi. Responda com "S" ou "N": ')).upper()
        if resposta == 'N':
            break

for posicao, atletas in enumerate(jogadores, 1):
    print(f'{posicao} - {atletas}')