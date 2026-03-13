r = 'S'
s = q = m = 0
while r in 'Ss':
    n = int(input('digite um numero: '))
    s += n
    q += 1
    if q == 1:
        maior = menor = n
    else:
        if n > maior:
            maior = n
        if n < menor:
            menor = n
    r = str(input('deseja continuar ? [S/N]: ')).upper().strip()[0]
m = s / q
print('acabou, voce digitou {} numeros e a media deles foi {}'.format(q, m))
