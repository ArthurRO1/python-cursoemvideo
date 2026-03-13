s = float(input('qual o salario do funcionario ? '))
if s >= 1250:
   ns = (s*1.10)
   print('seu novo salario com o aumento de 10% é {}'.format(ns))
else:
    ns = (s*1.15)
    print('seu novo salario com 15% de aumento é {}'.format(ns))
