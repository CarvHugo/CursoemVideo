cidade = input('Digite o nome de uma cidade e o sistema verificará se ela começa com "Santo": ')
cid = cidade.lower().title()
lista = cid.split()
print('O sistema acusou: {}'.format('Santo' in lista[0]))
