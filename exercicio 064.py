n = cont = s = 0
n = int(input('digite um numero(use 999 para parar): '))
while n != 999:
    s += n
    cont += 1
    n = int(input('digite um numero(use 999 para parar): '))
print('fim, voce digitou {} numeros e a soma entre eles foi {}'.format(cont, s))
    
