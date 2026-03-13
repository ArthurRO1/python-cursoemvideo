ficha= []
while True:
    n = str(input('nome: '))
    n1 = int(input('nota 1: '))
    n2 = int(input('nota 2: '))
    m = (n1 + n2) / 2
    ficha.append([n, [n1, n2], m])
    r = str(input('quer continuar ? '))
    if r in 'Nn':
        break
print(f'{"NO.":<4}{"NOME":<10}{"MEDIA":<8}')
for i, a in enumerate(ficha):
    print(f'{i:<4}{a[0]:<10}{a[2]:>8.1f}')
while True:
    opc = int(input('mostrar notas de qual aluno?  '))
    if opc == 999:
        print('finalizando')
        break
    if opc <= len(ficha) -1:
        print(f'notas de {ficha[opc][0]} são {ficha[opc][1]}')
    
