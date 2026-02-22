print('Monte sua própria P.A de 10 termos!')
n1 = int(input('Digite o primeiro termo de uma P.A: '))
r = int(input('Digite a razão desta P.A: '))
print(f'A P.A de razão {r} e primeiro termo {n1} tem os seguintes termos: {n1} --> ', end='')
c = 1
while c < 10:
    print(r*c + n1, '--> ', end='')
    c += 1
print('FIM!', end='')