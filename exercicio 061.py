p = int(input('digite o primeiro termo: '))
r = int(input('digite a razão: '))
t = p
c = 1

while c <= 10:
    print('{} /'.format(t), end= '')
    t = t + r
    c += 1
