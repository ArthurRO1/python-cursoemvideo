from random import randint
c = randint(0, 10)
print('pensei em um numero. consegue adivinhar entre 0 e 10 ?')
a = False
p = 0
while not a:
    j = int(input('qual é o seu palpite ? '))
    p += 1  
    if j == c:
        a = True
    else:
        if j < c:
            print('mais....tente novamente')
        else:
            print('menos tente novamente')
print('acertou com {} palpites'.format(p))    
