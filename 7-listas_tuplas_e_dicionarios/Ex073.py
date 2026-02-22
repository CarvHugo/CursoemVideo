print('Colocação do Brasileirão 2025:')
brasileirao = ('Flamengo', 'Cruzeiro', 'Bragantino', 'Palmeiras', 'Bahia', 'Fluminense', 'Atlético-MG', 'Botafogo', 'Mirassol', 'Corinthians', 'Grêmio', 'Ceará SC', 'Vasco da Gama', 'São Paulo', 'Santos', 'EC Vitória', 'Internacional', 'Fortaleza', 'Juventude', 'Sport Recife')
time = 0
colocacao = 1
for posicao, times in enumerate(brasileirao, 1):
    print(f'{posicao}º lugar: {times}')

print('\nAgora mostrando apenas os 4 primeiros colocados da tabela: ')
while True:
    print(f'{colocacao}º lugar: {brasileirao[time]}')
    colocacao += 1
    time += 1
    if colocacao > 4:
        break
time = 16
colocacao = 17

print('\nAgora mostrando apenas os 4 últimos colocados da tabela: ')
while True:
    print(f'{colocacao}º lugar: {brasileirao[time]}')
    colocacao += 1
    time += 1
    if colocacao > 20:
        break
time = 0
colocacao = 1

print('\nAgora os times em ordem alfabética:')
print(sorted(brasileirao))

print(f'\nO time {brasileirao[8]} está na {brasileirao.index("Mirassol") + 1}º colocação!')