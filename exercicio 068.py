from random import randint
v = 0
while True:
    j = int(input('diga o valor: '))
    c = randint(0, 10)
    total = j + c
    tipo = ' '
    while tipo not in 'PI':
        tipo = str(input('par ou impar ? ')).strip().upper()[0]
    print(f'voce jogou {j} e o computador jogou {c}. total {total}')
    if tipo == 'P':
        if total % 2 == 0:
            print('vc venceu')
            v += 1
        else:
            print('vc perdeu')
            break
    elif tipo == 'I':
        if total % 2 == 1:
            print('vc venceu')
            v += 1
        else:
            print('vc perdeu')
            break
print(f'vc venceu {v} vezes')
