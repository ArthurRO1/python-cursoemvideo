temp = []
princ = []
mai = men = 0
while True:
    temp.append(str(input('nome: ')))
    temp.append(float(input('peso: ')))
    if len(princ) == 0:
        mai = men = temp[1]
    else:
        if temp[1] > mai:
            mai = temp[1]
        if temp[1] < men:
            men = temp[1]
    princ.append(temp[:])
    temp.clear()
    resp = str(input('quer contunuar ? [S/N] '))
    if resp in 'Nn':
        break
print(princ)
print(len(princ))
print(f'maior{mai}')
print(f'menor{men}')
