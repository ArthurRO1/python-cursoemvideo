print('='*4, 'exercicio 022', '='*4)
name = input('digite o nome completo: ').strip()
print('seu nome em maiusculo é: ', name.upper())
print('seu nome em minusculo é: ', name.lower())
print('tem {} letras'.format(len(name)-name.count(' ')))
print('seu primeiro nome tem {} letras'.format(name.find(' ')))
separar = name.split()
print(separar)

