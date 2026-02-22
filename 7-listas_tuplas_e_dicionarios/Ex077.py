aleatoriedades = ('Casa', 'Boneca', 'Caixa', 'Guitarra', 'Joias', 'Oleo', 'Paixao', 'Cor', 'Lata')
vogais = ('A','E','I','O','U')
for palavras in aleatoriedades:
    print(f'\nNa palavra {palavras.upper()}, temos as vogais: ', end='')
    for letras in palavras.upper():
        if letras in vogais:
            print(letras, end=' ')