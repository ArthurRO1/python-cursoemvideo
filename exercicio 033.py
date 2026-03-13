n1 = int(input('digite um numero: '))
n2 = int(input('digite outro numero: '))
n3 = int(input('digite outro numero: '))
if n1<n2 and n1<n3:
    menor = n1
    print('menor', menor)
else:    
    if n2<n1 and n2<n3:
        menor = n2
        print('menor', menor)
    else:
        print('menor', n3)
if n1>n2 and n1>n3:
    maior = n1
    print('maior',  maior)
else:
    if n2>n1 and n2>n3:
        maior = n2
        print('maior',  maior)
    else:
        print('maior',  n3)
    
    
    
                        
