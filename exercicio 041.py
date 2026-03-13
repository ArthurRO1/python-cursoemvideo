print('exercicio 042')
l1 = float(input('qual o primeiro lado ? '))
l2 = float(input('qual o segundo lado ? '))
l3 = float(input('qual o terceiro lado ? '))
tr = (l1 + l2 + l3)/3
if tr == l1 and tr == l2 and tr == l3:
    print('triangulo equilatero')
elif l1 == l2 or l1 == l3 or l2 == l3:
    print('trinagulo isoselis')
else:
    print('triangulo escaleno')
