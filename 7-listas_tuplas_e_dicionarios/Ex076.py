print('Lista de compras!')
compras = ('Arroz', 11.90, 'Feijão', 15.00, 'Batata', 3.50, 'Carne', 59.80)
print('-' * 40)
for alimentos in range(0,8,2):
    print(f'{compras[alimentos]:.<30}R$ {compras[alimentos+1]:>.2f}')
print('-' * 40)