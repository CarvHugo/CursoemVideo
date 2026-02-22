print('Calculadora de preços! Digite o nome e o preço de um produto para que o sistema faça a soma e análise!')
resposta = 'S'
soma_produtos = 0
produto_barato = 0
nome_produto_barato = ''
produtos_mais_de_mil_reais = 0
contador = 0

while resposta == 'S':
    nome_produto = str(input('Digite o nome do produto a ser comprado: '))
    preco_produto = float(input('Digite o preço do produto a ser comprado: '))

    contador += 1
    soma_produtos += preco_produto

    if contador == 1:
        produto_barato = preco_produto
        nome_produto_barato = nome_produto
    else:
        if preco_produto < produto_barato:
            produto_barato = preco_produto
            nome_produto_barato = nome_produto

    if preco_produto > 1000:
        produtos_mais_de_mil_reais += 1

    resposta = str(input('Deseja continuar?(S/N): ')).title()[0]
    if resposta == 'N':
        break

print(f'O total gasto na compra é R${soma_produtos:.2f}.')
print(f'O produto mais barato da compra foi {nome_produto_barato}, que custou R${produto_barato:.2f}.')
if contador == 1:
    print(f'Essa compra tem o total de {produtos_mais_de_mil_reais} produto que custou mais de mil reais.')
else:
    print(f'Essa compra tem o total de {produtos_mais_de_mil_reais} produtos que custaram mais de mil reais.')