print('=*4 exercicio 040 =*4')
n1 = float(input('digite a primeira nota: '))
n2 = float(input('digite a segunda nota: '))
n3 = float(input('digite a terceira nota: '))
nt = (n1 + n2 + n3)/3
if nt < 5.0:
    print('reprovado {}'.format(nt))
elif nt == 5.0 or nt < 7.0:
    print('recuperação {}'.format(nt))
elif nt > 7.0 or nt == 7.0:
    print ('vc passou {}'.format(nt))
