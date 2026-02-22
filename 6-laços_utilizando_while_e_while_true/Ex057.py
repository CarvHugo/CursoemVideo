sexo = ''
while sexo != 'M' and sexo != 'F':
    sexo = str(input('Digite o seu sexo[M/F]: ')).upper().strip()[0]
    if sexo != 'M' and sexo != 'F':
        print('Erro! Digite novamente com "M" ou "F"')
if sexo == 'F':
    print('Sexo feminino registrado!')
elif sexo == 'M':
    print('Sexo masculino registrado!')

#while sexo not in 'MmFf':
#Também seria possível utilizar o while sexo not in 'MmFf'