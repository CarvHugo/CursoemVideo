def area(largura, comprimento):
    a = largura * comprimento
    return a

print('Controle de Terrenos')
print('-'*20)
larg = float(input('Largura(m): '))
comp = float(input('Comprimento(m): '))
resultado = (area(larg,comp))
print(f'A área de um terreno de {larg}m x {comp}m é de {resultado}m².')