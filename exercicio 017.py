import math
print('='*4, 'exercicio 017', '='*4)
print('descubra a hipotenusa')
ca = int(input('digite o cateto adjacente: '))
co = int(input('digite o cateto oposto: '))
h2 = (ca**2+co**2)
h = math.sqrt(h2)
print('hipotenusa é {}'.format(h))
