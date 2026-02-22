from time import sleep
from math import trunc
print('---===---===---===---Banco Moeda---===---===---===---')
valor_sacado = int(input('Digite o valor que você deseja sacar: R$'))
cinquenta_ced = valor_sacado % 50
cinquenta_reais = valor_sacado / 50
vinte_reais = 0
dez_reais = 0
um_real = 0
if cinquenta_ced != 0:
   vinte_ced = cinquenta_ced % 20
   vinte_reais = cinquenta_ced / 20
   if vinte_ced != 0:
       dez_ced = vinte_ced % 10
       dez_reais = vinte_ced / 10
       if dez_ced != 0:
           um_real = dez_ced / 1

print('Aguardando a contagem das notas...')
sleep(1)
print(f'{trunc(cinquenta_reais)} notas de 50 reais.')
sleep(1)
print(f'{trunc(vinte_reais)} notas de 20 reais.')
sleep(1)
print(f'{trunc(dez_reais)} notas de 10 reais.')
sleep(1)
print(f'{trunc(um_real)} notas de 1 real.')
sleep(1)