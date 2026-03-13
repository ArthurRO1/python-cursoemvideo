from random import randint

def sorteia(lista):
    for cont in range(0, 5):
        lista.append(randint(1, 10))



def somapar(lista):
    s = 0
    for v in lista:
        if v % 2 == 0:
            s += v
    print(s)
            
    

n = list()
sorteia(n)
print(n)
somapar(n)

