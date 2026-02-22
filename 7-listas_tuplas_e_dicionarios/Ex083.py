pesquerda = []
pdireita = []
expressao = str(input('Digite a expressão matemática desejada e o sistema verificará sua validade: '))

#O código irá apenas verificar se o número de parênteses correspondem em uma operação matemática!
#Ex: (2+5) * (3-1)
#Ex: 5+6

for caracteres in expressao:
    if caracteres == '(':
        pesquerda.append(caracteres)
    if caracteres == ')':
        pdireita.append(caracteres)
if pesquerda.count('(') == pdireita.count(')'):
    print('A expressão digitada está correta!')
else:
    print('A expressão digitada está incorreta!')
