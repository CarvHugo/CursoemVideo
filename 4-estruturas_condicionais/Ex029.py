vel = int(input('O sistema irá ler a velocidade do veículo em Km/h e dirá se ele está normal ou muito rápido: '))
if vel >= 81:
    print('O veículo está acima do limite permitido de 80Km/h e pagará multa de R${:.2f}'.format((vel - 80) * 7))
else:
    print('Está em velocidade regular!')
print('Fim')
