print('=*4 exercicio 036 =*4')
vc = float(input('qual o valor da casa ? '))
vs = float(input('qual o valor do salario ? '))
ano = float(input('quantos anos quer pagar ? '))
vt = (vc/(vs*0.3))/12
if vt <= ano:
    print('emprestimo concluido com sucesso!')
else:
    print('emprestimo negado:(')
