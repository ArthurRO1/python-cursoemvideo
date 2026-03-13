print('exercicio 051')
print('PA')
pt = int(input('primeiro termo de uma PA: '))
r = int(input('digite a razão: '))
d = pt + 10 * r
for c in range(pt, d, r):
    print(' {} '.format(c), end=' ')
