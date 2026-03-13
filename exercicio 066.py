n = c = s = 0
while True:
    n = int(input('digite um numero: '))
    if n == 999:
        break
    c += 1
    s += n
print(f'teve {c} numeros e a soma é {s}')
