print('='*4, 'teste', '='*4)
nome = input('qual é o seu nome ? ')
print('seja bem vindo {:=^10}!'.format(nome))
print('='*4, 'teste 2', '='*4)
n1 = int(input('digte um numero: '))
n2 = int(input('digite outro numero: '))
s = n1 + n2
su = n1 - n2
d = n1 / n2
m = n1 * n2
di = n1 // n2
p = n1 ** n2
print('a soma é: {}, a subitração é: {}, o produto é: {}, a divisao é: {:.3f}, o resto é: {}, e a potencia é: {}'.format(s, su, m, d, di, p))
print('='*4, 'desafio 005', '='*4)
print('nesse desafio vamos descobrir o numero sucessor e atecessor do digitado por você')
n = int(input('digite um numero: '))
print('o seu antecesor é: {}, e o seu sucessor é: {}'.format(n-1, n+1))
print('='*4, 'desafio 006', '='*4)
print('nesse desafio o numero que você escolher vai aprensentar o dobro triplo e sua raiz quadrada')
dtr = int(input('digite um numero: '))
print(dtr*2, 'é o seu dobro')
print(dtr*3, 'é o seu triplo')
print(dtr//(dtr/2))

          

        
