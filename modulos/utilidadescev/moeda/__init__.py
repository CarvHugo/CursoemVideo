def metade(dinheiro, show=True):
    dinheiro /= 2
    if not show:
        return dinheiro
    else:
        return f'R${dinheiro:.2f}'.replace('.', ',')

def dobro(dinheiro, show=True):
    dinheiro *= 2
    if not show:
        return dinheiro
    else:
        return f'R${dinheiro:.2f}'.replace('.', ',')

def aumentar(dinheiro=0, aumento=0, show=True):
    porcentagem = 100
    porcentagem += aumento
    dinheiro *= (porcentagem / 100)
    if not show:
        return dinheiro
    else:
        return f'R${dinheiro:.2f}'.replace('.', ',')


def diminuir(dinheiro=0, diminuicao=0, show=True):
    porcentagem = 100
    porcentagem -= diminuicao
    dinheiro *= (porcentagem / 100)
    if not show:
        return dinheiro
    else:
        return f'R${dinheiro:.2f}'.replace('.', ',')

def moeda(dinheiro):
    return f'R${dinheiro:.2f}'.replace('.',',')

def resumo(dinheiro=0, aumento=0, diminuicao=0):
    print('-' * 34)
    print(f'RESUMO DO VALOR'.center(34))
    print('-' * 34)
    dados = dict()
    dados['Preço analisado'] = moeda(dinheiro)
    dados['Dobro do preço'] = dobro(dinheiro)
    dados['Metade do preço'] = metade(dinheiro)
    dados[f'{aumento}% de aumento'] = aumentar(dinheiro, aumento)
    dados[f'{diminuicao}% de redução'] = diminuir(dinheiro, diminuicao)
    for chave, valor in dados.items():
        print(f'{chave}:      \t{valor}')
    print('-' * 34)