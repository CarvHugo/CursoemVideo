def fatorial(numero=1, show=True):
    """
    ---> Calcula o fatorial de um número.
    :param numero: Número o qual será feito o fatorial
    :param show: Parâmetro que mostrará o cálculo caso esteja em True e deixará de mostrar caso seja False.
    :return: Valor do fatorial do número escolhido.
    """
    fat = 1
    for contador in range(numero, 0, -1):
        if show:
            if contador == 1:
                print(contador, end=' = ')
            else:
                print(contador, end=' x ')
        fat *= contador
    return fat
print(fatorial(5))