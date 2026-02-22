#Este código aceita, no mínimo, duas pessoas cadastradas!
cadastro = []
resposta = 'S'
pesos = []
while resposta == 'S':
    nome = str(input(f'Digite o nome da {len(cadastro) + 1}º pessoa: ')).title()
    peso = float(input(f'Digite o peso da {len(cadastro) + 1}º pessoa em Kgs: '))
    cadastro.append([nome,peso])

    resposta = str(input('Deseja continuar?(S/N): ')).upper().strip()[0]
    if resposta == 'N':
        break
    while resposta not in ('S','N'):
        resposta = str(input('Não entendi bem. Digite novamente a sua resposta(S/N): ')).upper().strip()[0]
print(cadastro)
print(f'{len(cadastro)} pessoa(s) foi/foram cadastrada(s)')

for info in cadastro:
    pesos.append(info[1])
pesos = sorted(pesos)

maior1 = (pesos[-1])
maior2 = (pesos[-2])
menor1 = (pesos[0])
menor2 = (pesos[1])

print(f'Os mais pesados pesam {maior1}Kg e {maior2}Kg e são: ', end='')
for info in cadastro:
    if info[1] == maior1:
        print(info[0], end=' ')
    if info[1] == maior2:
        print(info[0], end=' ')
print(f'\nOs mais leves pesam {menor1}Kg e {menor2}Kg e são: ', end='')
for info in cadastro:
    if info[1] == menor1:
        print(info[0], end=' ')
    if info[1] == menor2:
        print(info[0], end=' ')