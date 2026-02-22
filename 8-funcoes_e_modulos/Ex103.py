#Este código, apesar das mensagens de alerta, funciona neste cenário com o programa principal definido desta forma.
#em outras cincurstâncias, esta função pode se tornar instável.
def ficha(nome='<desconhecido>', gols=0):
    if gols.isnumeric() and str(gols):
        gols = int(gols)
    else:
        gols = 0
    if nome.strip() == '':
        nome = '<desconhecido>'
    return f'O jogador {nome} fez {gols} gol(s) no campeonato!'

jogador = str(input('Jogador: ')).strip().title()
pontos = str(input('Número de Gols: ')).strip()
print(ficha(jogador, pontos))