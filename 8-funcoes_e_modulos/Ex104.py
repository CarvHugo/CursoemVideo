def leiaint(mensagem):
    novo_input = input(mensagem)
    while not novo_input.isnumeric():
        novo_input = input(f'\033[31mERRO! Digite um número inteiro: \033[m') #---> Tinge a mensagem de vermelho
    return int(novo_input)

numero = leiaint('Digite um número: ')
print(f'Você acabou de digitar o número {numero}')