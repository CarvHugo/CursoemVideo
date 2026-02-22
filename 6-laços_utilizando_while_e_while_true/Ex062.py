print('Monte a sua própria P.A de 10 termos ou personalizada!')
n1 = int(input('Digite o primeiro termo da P.A: '))
r = int(input('Digite a razão da P.A: '))
print(f'A P.A de razão {r} e primeiro termo {n1} tem os seguintes termos: {n1} ---> ', end='')
c = 1
while c <= 9:
    print(r*c + n1, '---> ', end='')
    c += 1
    if c == 10:
        print ('FIM')
t = int(input('\nDeseja mostrar mais termos? Se sim, digite o número, senão digite 0: '))
if t == 0:
    print('Fim!')
else:
    print(f'Os termos seguintes da mesma P.A são: ', end='')
    while c <= t+9:
        print(r*c + n1, '---> ', end='')
        c += 1
        if c > t+9:
            print('FIM!')
