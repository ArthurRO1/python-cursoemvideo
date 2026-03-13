n = []
ma = 0
me = 0
for c in range(0, 5):
    n.append(int(input(f'digite um valor para a posição {c}: ')))
    if c == 0:
        ma = me = n[c]
    else:
        if n[c] > ma:
           ma = n[c]
        if n[c] < me:
            me = n[c]
print(f'voce digitou os valores {n}')
print(f'menor valor {me}', end=' ')
for i,v in enumerate(n):
    if v == me:
        print(f'{i}', end=' ')
print(f'maior valor{ma}', end=' ')
for i, v in enumerate(n):
    if v == ma:
        print(f'{i}')

    
