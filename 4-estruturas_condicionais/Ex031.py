dist = int(input('Digite a distância percorrida em Km da viagem e o sistema calculará o preço da passagem: '))
if dist > 200:
    print('O Valor calculado foi de R${:.2f}'.format(dist * 0.45))
else:
    print('O valor calculado foi de R${:.2f}'.format(dist * 0.50))
print('----FIM----')