def leiaint(mensagem='Digite um número inteiro: '):
    while True:
        try:
            valor = int(input(mensagem))
        except KeyboardInterrupt:
            print('\033[31mO usuário preferiu não digitar o dado.\033[m')
            return 0
        except ValueError:
            print('\033[31mValor inválido digitado!\033[m')
        else:
            return valor

def leiareal(mensagem='Digite um número real: '):
    while True:
        try:
            valor = input(mensagem).strip()
            valor = valor.replace(",",".")
            valor = float(valor)
        except KeyboardInterrupt:
            print('\033[31mO usuário preferiu não digitar o dado.\033[m')
            return 0.0
        except ValueError:
            print('\033[31mValor inválido digitado!\033[m')
        else:
            return valor


numero_inteiro = leiaint()
numero_real = leiareal()
print(f'os valores digitados foram {numero_inteiro} e {str(numero_real).replace(".",",")}.')