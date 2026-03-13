n = int(input('digite um numero: '))
u = n // 1 % 10
d = n // 10 % 10
c = n // 100 % 10
m = n // 1000 % 10
print('ele tem {} unidade'.format(u))
print('ele tem {} dentenas'.format(d))
print('ele tem {} centenas'.format(c))
print('ele tem {} milesimos'.format(m))
      
