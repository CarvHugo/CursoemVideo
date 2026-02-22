nome = input('Digite o seu nome completo e o sistema mostrará seus primeiro e último nomes: ').strip().title().split()
print('O primeiro nome é: {}'.format(nome[0]))
print('O último nome é: {}'.format(nome[len(nome)-1]))