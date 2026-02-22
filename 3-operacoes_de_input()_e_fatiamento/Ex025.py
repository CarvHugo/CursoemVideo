nome = input('Digite o nome de uma pessoa e o sistema verificará se ela possui "Silva" no nome: ').strip()
nom = nome.title()
print('Há "Silva" no nome? ---> {}'.format('Silva' in nom))
