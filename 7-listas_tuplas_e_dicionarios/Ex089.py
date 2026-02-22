lista = []
from time import sleep
resposta = 'S'
while resposta == 'S':
    nome = str(input('Nome: ')).title()
    nota1 = float(input('Nota 1: '))
    nota2 = float(input('Nota 2: '))
    lista.append([nome, nota1, nota2])
    resposta = str(input('Deseja continuar?(S/N) ')).strip().upper()[0]
    while resposta not in ('S', 'N'):
        resposta = str(input('Não entendi bem. Responda com S ou N: ')).strip().upper()[0]
    if resposta == 'N':
        print('=-' * 36)
        break
print(f'No. Nome    MÉDIA')
print('-' * 25)
for numero, aluno in enumerate(lista):
    print(f'{numero}   {aluno[0]}    {(aluno[1] + aluno[2]) / 2}')
print('-' * 36)

numero_lista = -1
while numero_lista != 999:
    if numero_lista in range(0, len(lista)):
        print(f'As notas de {lista[numero_lista][0]} são {lista[numero_lista][1]} e {lista[numero_lista][2]}.')
        print('-' * 72)
    numero_lista = int(input('Digite o número do aluno para ver as suas notas(999 para parar): '))
print('Encerrando o programa...')
sleep(2)
print('Obrigado! Volte sempre!')