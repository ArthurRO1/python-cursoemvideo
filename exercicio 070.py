tot = totmil = men = cont = 0
barat = ' '
while True:
    prod = str(input('nome do produto: '))
    prec = float(input('preço do produto: R$'))
    cont += 1
    tot += prec
    if prec >= 1000:
        totmil += 1
    if cont == 1 or prec < men:
        men = prec
        barat = prod
    resp = ' '
    while resp not in 'SN' :
        resp = str(input('quer continuar ? [S, N]: ')).strip().upper()[0]
    if resp == 'N':
        break
print(f'o total da compra foi R${tot:.2f}')
print(f'existem {totmil} produtos de mais de 1000 reai')
print(f'o menor valor de umdesses produtos é {barat}')
    
