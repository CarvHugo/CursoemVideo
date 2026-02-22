pesos = []
print('Digite o peso de cinco pessoas em kg e o sistema retornará o maior e o menor peso.')
for p in range(0,5):
    peso = float(input(''))
    pesos.append(peso)
maior = max(pesos)
menor = min(pesos)
print('O maior peso é de {:.1f}kg e o menor é de {:.1f}kg.'.format(maior, menor))