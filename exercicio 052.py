n = int(input('digite um numero: '))
t = 0
for c in range(1, n + 1):
    if n % c == 0:
        print('\033', end=' ')
        t += 1
    else:
        print('\033', end=' ')
    print('{}'.format(c), end=' ')
print('numero {} foi divisivel {} vezes'.format(n, t))
if t ==2:
      print('e por isso ele é primo')
else:
     print('e por isso ele não é primo')
