ex = str(input('digite sua expressão: '))
pilha = []
for s in ex:
    if s == '(':
        pilha.append('(')
    elif s == ')':
        if len(pilha) > 0:
            pilha.pop()
        else:
            pilha.append(')')
            break
if len(pilha) == 0:
    print('sua expressão esta correta')
else:
    print('sua expressão esta invalida')

