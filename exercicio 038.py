print('=*4 exercicio 038 =*4')
n1 = int(input('digite um numero: '))
n2 = int(input('digite o segundo numero: '))
if n1 > n2:
    print('o primeiro valor({}) é maior'.format(n1))
elif n1 < n2:
    print('o segundo valor({}) é maior'.format(n2))
elif n1 == n2:
    print('os valores {} e {} são iguais'.format(n1, n2))
