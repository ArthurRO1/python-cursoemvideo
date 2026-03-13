import math
print('='*4, 'exercicio 018', '='*4)
print('sen coss e tg')
n = int(input('digite um angulo: '))
sen = (math.sin(math.radians(n)))
cos = (math.cos(math.radians(n)))
tan = (math.tan(math.radians(n)))
print('sen: {}, cos: {}, tg: {}'.format(sen, cos, tan))
