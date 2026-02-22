casa = float(input('Simule aqui o financiamento de sua casa própria. Digite o valor de compra da casa: '))
sal = float(input('Agora, digite o valor de seu salário mensal: '))
anos = int(input('Digite o tempo em anos de financiamento desejado: '))
prest = (casa / (anos * 12))
if prest <= (0.3 * sal):
    print('Financiamento aprovado! A prestação mensal será de R${:.2f}.'.format(prest))
else:
    print('Financiamento negado! Valor das prestações de R${:.2f} são incompatíveis com o valor do salário de R${}.'.format(prest, sal))