print('Detector de Palíndromos!')
frase = input('Digite uma frase ou palavra qualquer e o sistema identificará se ela é um palíndromo: ').upper().strip()
frase = ''.join(frase.split())
if frase == frase[::-1]:
    print('A frase {} inversa é {}, portanto é um palíndromo!'.format(frase, frase[::-1]))
else:
    print('A frase {} inversa é {}, portanto não é um palíndromo!'.format(frase, frase[::-1]))