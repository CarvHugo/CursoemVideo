def notas(*nota, situacao=False):
    """
    ---> Função que analisa a nota e situação de vários alunos, imprimindo o conteúdo analisado em um dicionário.
    :param nota: Notas dos alunos
    :param situacao: Valor opcional, no qual pode mostrar a situação do aluno.
    :return: Dicionário com várias informações.
    """
    dicionario = dict()
    dicionario['total'] = len(nota)

    maior = nota[0]
    menor = nota[0]
    soma = 0

    for ponto in nota:
        if ponto > maior:
            maior = ponto
            dicionario['maior'] = maior
        if ponto < menor:
            menor = ponto
            dicionario['menor'] = menor
        soma += ponto
    media = soma/len(nota)
    dicionario['media'] = round(media,2)

    if situacao:
        relacao = ''

        if 0 <= media <= 5.9:
            relacao = 'Ruim'

        elif 6 <= media <= 7.9:
            relacao = 'Regular'

        elif 8 <= media < 10:
            relacao = 'Boa'

        elif media == 10:
            relacao = 'Excelente'

        dicionario['situação'] = relacao

    return dicionario


resposta = notas(3.4, 8, 10, 4, situacao=True)
print(resposta)