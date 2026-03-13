import random
print('='*4, 'exercicio 019','='*4)
print('aluno aleatorio')
n1 = input('primeiro aluno: ')
n2 = input('segundo aluno: ')
n3 = input('terceiro aluno: ')
lista = [n1, n2, n3]
escolhido = random.choice(lista)
print('aluno escolhido foi: {}'.format(escolhido))
