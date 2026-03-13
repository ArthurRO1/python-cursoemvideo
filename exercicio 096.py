def area(l, c):
    a = l * c
    print('a area do terreno é {}'.format(a))

    
print(' controle de terrenos ')
print('-' * 20)
l = float(input('largura (m): '))
c = float(input('comprimento (m): '))
area(l, c)

