import random
print('='*4, 'exercicio 020', '='*4)
print('ordem de alunos diferente')
n1 = input('digite um nume de um aluno: ')
n2 = input('digite outro nome: ')
n3 = input('digite outro nome: ')
lista = [n1, n2, n3]
random.shuffle(lista)
print('a ordem vai ser:')
print(lista)
