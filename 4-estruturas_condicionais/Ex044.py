print('Vamos ao pagamento do produto!')
valor = float(input('Digite o valor do produto comprado em reais: '))
print('R${}.'.format(valor))
vista = valor * 0.9
vistac = valor * 0.95
par2 = valor
print('Digite o número correspondente à forma de pagamento desejada: ')
print('1. Dinheiro ou cheque à vista.')
print('2. Cartão à vista.')
print('3. 2x no cartão.')
print('4. 3x ou mais no cartão.')
pagamento = (int(input('Resposta: ')))
if pagamento == 1:
    print('O pagamento no dinheiro ou cheque à vista dá 10% de desconto no valor do produto.')
    print('Preço final: R${:.2f}.'.format(vista))
elif pagamento == 2:
    print('O pagamento no cartão à vista dá 5% de desconto no valor do produto.')
    print('Preço final: R${:.2f}.'.format(vistac))
elif pagamento == 3:
    print('O pagamento parcelado em 2x é totalmente sem juros.')
    print('Preço final: 2x de R${:.2f}, totalizando R${:.2f}.'.format(par2 / 2 ,par2))
elif pagamento == 4:
    print('O pagamento parcelado em 3x ou mais possui 20% de juros.')
    meses = int(input('Digite a quantidade de parcelas desejadas: '))
    par3m = (valor * 1.2) / meses
    print('O preço final das parcelas é de {}x de R${:.2f}, totalizando R${:.2f}.'.format(meses, par3m, valor * 1.2))
else:
    print('Opção de pagamento inválida! Tente novamente.')