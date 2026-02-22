print('Calculadora de IMC!')
altura = float(input('Digite a sua altura em metros: '))
peso = float(input('Digite a sua massa corpórea em Kg: '))
imc = peso / altura**2
print('Seu IMC é de {:.1f}Kg/m².'.format(imc))
if imc < 18.5:
    print('Você está abaixo do peso.')
elif 18.5 <= imc < 25:
    print('Você está no peso ideal.')
elif 25 <= imc < 30:
    print('Você está com sobrepeso.')
elif 30 <= imc < 40:
    print('Você está com obesidade.')
else:
    print('Você está com obesidade mórbida.')