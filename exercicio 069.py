t18 = th = tm20 = 0
while True:
    i = int(input('idade: '))
    s = ' '
    while s not in 'MF':
        s = str(input('sexo(MF): ')).strip().upper()[0]
    if i >= 18:
        t18 += 1
    if s == 'M':
        th += 1
    if i <= 20 and s == 'F':
        tm20 += 1

    resp = ' '
    while resp not in 'SN':
        resp= str(input('quer continuar ? [S/N]')).strip().upper()[0]
    if resp == 'N':
        break
print(f'total de pessoas com mais de 18 anos {t18}')
print(f'total de homens é {th}')
print(f'mulheres com menos de 20 anos são {tm20}')

