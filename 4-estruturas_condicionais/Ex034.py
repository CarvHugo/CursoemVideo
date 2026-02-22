sal = float(input('\033[33mDigite o salário do funcionário e veja de quanto irá ser o aumento dele: '))
if sal > 1250:
    print('\033[32mO salário receberá um aumento de 10% e seu valor total será de R${:.2f}.'.format(sal * 1.10))
else:
    print('\033[32mO salário receberá um aumento de 15% e seu valor total será de R${:.2f}.'.format(sal * 1.15))
print('-----FIM-----')