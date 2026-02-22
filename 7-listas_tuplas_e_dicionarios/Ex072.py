print('Digite um número inteiro de 0 a 20 e veja ele escrito por extenso!')
numeros = 'Zero', 'Um', 'Dois', 'Três', 'Quatro', 'Cinco', 'Seis', 'Sete', 'Oito', 'Nove', 'Dez', 'Onze', 'Doze', 'Treze', 'Quatorze', 'Quinze', 'Dezesseis', 'Dezessete', 'Dezoito', 'Dezenove', 'Vinte'
numero = int(input('Numero: '))
while numero > 20 or numero < 0:
    numero = int(input('Entrada incorreta! Digite um número válido: '))
else:
    print(numeros[numero])