n1 = int(input('primeiro valor: '))
n2 = int(input('segundo valor: '))
op = 0
while op != 5:
    print('''[1]soma
[2]multiplicação
[3] maior
[4] novos numeros
[5] sair do programa''')
    op = int(input('Qual é sua escolha ? '))
    if op == 1:
        soma = n1 + n2
        print('a soma entre {} + {} = {}'.format(n1, n2, soma))
    elif op == 2:
        m = n1 * n2
        print('a multiplicação de {} x {} = {}'.format(n1, n2, m))
    elif op == 3:
        if n1 > n2:
            print('O numero {} é o maior'.format(n1))
        else:
            print('O numero {} é o maior'.format(n2))
    elif op == 4:
        n1 = int(input('primeiro valor: '))
        n2 = int(input('segundo valor: '))
    elif op == 5:
        print('finalizando...')
    else:
        print('erro tente novamente')
print('fim do programa')
