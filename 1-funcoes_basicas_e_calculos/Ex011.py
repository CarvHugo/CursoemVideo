h = float(input('Calculadora de m² para pintar paredes! Digite a altura da parede a ser trabalhada: '))
b = float(input('Digite agora a largura da parede: '))
a = b * h
latas = a / 2
print('A área da parede é de {:.2f}m² e a quantidade de tinta para pintá-la é de {:.2f}L.'.format(a, latas))
