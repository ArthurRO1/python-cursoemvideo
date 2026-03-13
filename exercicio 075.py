n = (int(input('digite um numero: ')), int(input('digite um numero: ')), int(input('digite um numero: ')), int(input('digite um numero: ')))
print(f'foram apresentados {n.count(9)} numeros 9.')
print(f'foi apresentado o 3 na posição {n.index(3)+1}')
print('os valores pares digitdos foram: ')
for c in n:
    if c % 2 == 0:
        print(c, end=' ')
