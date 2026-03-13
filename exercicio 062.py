p = int(input('primeiro termo: '))
r = int(input('razão da PA: '))
te = p
c = 1
to = 0
m = 10
while m != 0:
    to = to + m
    while c <= to:
        print('{}'.format(te), end=' ')
        te += r
        c += 1
    m = int(input('deseja colocar mais ?'))
print('mostramos {}'.format(to))
