def leiadinheiro(mensagem):
    while True:
        novo_input = str(input(mensagem)).replace(',','.').strip()
        if novo_input.isalpha() or novo_input == '':
            print(f'\033[31mERRO! \"{novo_input}\" é uma entrada inválida!\033[m')
        else:
            return float(novo_input)