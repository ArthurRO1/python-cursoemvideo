from random import randint
lista = []
jogos = []
q = int(input('voce quer quntos jogos ? '))
tot = 1
while tot <= q:
    cont = 0
    while True:
        n = randint(1, 60)
        if n not in lista:
            lista.append(n)
            cont += 1
        if cont >= 6:
            break
    lista.sort()
    jogos.append(lista[:])
    lista.clear()
    tot += 1
    #print(q)
for i, l in enumerate(jogos):
    print(f'{i + 1}: {l}')
