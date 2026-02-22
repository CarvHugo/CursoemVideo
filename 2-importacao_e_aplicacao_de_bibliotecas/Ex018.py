from math import sin, cos, tan, radians
ang = int(input('Digite um ângulo qualquer de 0 à 360 e veja seu seno, cosseno e tangente: '))
rad = radians(ang)
print('O seno de {}º é {:.2f}\nO cosseno de {}º é {:.2f}\nA tangente de {}º é {:.2f}.'.format(ang, sin(rad), ang, cos(rad), ang, tan(rad)))
