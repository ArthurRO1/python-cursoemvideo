t1 = float(input('primeiro triangulo: '))
t2 = float(input('segundo triangulo: '))
t3 = float(input('terceiro triangulo: '))
if t1 < t2 + t3 and t2 < t1 + t3 and t3 < t2 + t1:
    print('pode formar um triangulo')
else:
    print('não pode formar um triangulo')
