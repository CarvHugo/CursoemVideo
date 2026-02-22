from datetime import date
def voto(ano):
    ano_vigente = date.today().year
    idade = ano_vigente - ano
    if idade < 16:
        return f'Com {idade} anos: O voto é proibido!'
    elif 16 <= idade < 18 or idade >= 70 :
        return f'Com {idade} anos: O voto é opcional!'
    else:
        return f'Com {idade} anos: O voto é obrigatório!'

print('O sistema verificará, com base em sua idade, se você está apto a votar!')
nascimento = int(input('Digite o seu ano de nascimento: '))
print(voto(nascimento))