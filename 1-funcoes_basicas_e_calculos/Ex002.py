cores = {'limpa':'\033[m',
         'vermelho':'\033[31m',
         'azul':'\033[34m',
         'amarelo':'\033[33m'}

nome = input('Digite o seu nome:')
print('É um prazer te conhecer,', nome + '!')
print('É um prazer te conhecer, {}{}{}!'.format(cores['azul'], nome, cores['limpa']))
