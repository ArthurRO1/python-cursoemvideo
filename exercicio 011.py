print('='*4, 'exercicio 011', '='*4)
print('pintar uma parede')
h = float(input('diga a altura da sua parede: '))
l = float(input('diga a largura da sua parede'))
mq = h*l
print('A área de {:.2f}x{:.2f} é {:.3f}m2'.format(h, l, mq))
pp = mq/2
print('para pintar essa parede vai precisar de {:.4f}'.format(pp))
