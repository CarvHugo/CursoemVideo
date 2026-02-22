def listagem():
    while True:
        print('-' * 36)
        print('MENU PRINCIPAL'.center(36))
        print('-' * 36)
        opcoes = ['Ver pessoas cadastradas', 'Cadastrar nova pessoa', 'Sair do sistema.']
        for numero, opcao in enumerate(opcoes):
            print(f'\033[33m{numero + 1}\033[m - \033[34m{opcao}\033[m')
        print('-' * 36)
        try:
            escolha = int(input('\033[32mSua Opção: \033[m'))
            if 1 > escolha or escolha > 3:
                print('\033[31mEscolha um valor inteiro válido de "1" a "3".\033[m')
        except ValueError:
            print('\033[31mDigite um número inteiro!\033[m')
        except KeyboardInterrupt:
            print('O usuário encerrou o programa de forma manual.')
            break
        else:
            if escolha == 1:
                print('-' * 36)
                print('PESSOAS CADASTRADAS'.center(36))
                print('-' * 36)
                with open('Listagem.txt', 'r', encoding="utf-8") as arquivo:
                    print(arquivo.read().rstrip())
            elif escolha == 2:
                print('-' * 36)
                print('NOVO CADASTRO'.center(36))
                print('-' * 36)
                while True:
                    try:
                        nome = str(input('Nome: '))
                        if not nome.replace(' ','').isalpha():
                            raise ValueError
                    except ValueError:
                        print('\033[31mDigite um nome com caracteres alfabéticos!\033[m')
                    except KeyboardInterrupt:
                        print('O usuário encerrou o programa de forma manual.')
                    else:
                        break
                while True:
                    try:
                        idade = int(input('Idade: '))
                    except ValueError:
                        print('\033[31mDigite um número inteiro!\033[m')
                    except KeyboardInterrupt:
                        print('O usuário encerrou o programa de forma manual.')
                    else:
                        break
                with open('Listagem.txt', 'a', encoding="utf-8") as arquivo:
                    arquivo.write(f'{nome:<20}        \t{idade:>3}\n')
            elif escolha == 3:
                print('-' * 36)
                print('Saindo do sistema... Até logo!')
                print('-' * 36)
                break