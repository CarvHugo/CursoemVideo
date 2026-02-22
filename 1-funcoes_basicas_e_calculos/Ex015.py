dias = int(input('Para calcular o resultado do preço do aluguel do carro, informe o número de dias de aluguel: '))
km = float(input('Informe os quilômetros rodados: '))
pdia = 60 * dias
pkm = 0.15 * km
total = pdia + pkm
print('O total a ser pago é de R${:.2f}'.format(total))