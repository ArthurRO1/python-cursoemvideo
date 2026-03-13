numeros = []
while True:
    n =(int(input('Digite um numero: ')))
    if n not in numeros:
        numeros.append(n)
        print('numero adicionado')
    else:
        print('numero ja existente')
    r = str(input('quer continuar ?[S/N]: '))
    if r in 'Nn':
        break
numeros.sort()
print(f'{numeros}')
    
    
