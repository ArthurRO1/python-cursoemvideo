lista = []
lp = []
li = []
while True:
    n = int(input('digite um numero: '))
    lista.append(n)
    if n % 2 == 0:
      lp.append(n)
    else:
        li.append(n)
    res = str(input('deseja continuar ?[S/N]: ')).strip().upper()
    if res in 'N':
        break
print(lista)
print(lp)
print(li)
        
