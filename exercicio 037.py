num = int(input('digite um numero inteiro: '))
print('''escolha uma das bases para conversão:
      [1] convrter para binario
      [2] converter para octal
      [3] converter para hexadecimal''')
opção = int(input('sua opção: '))
if opção == 1:
    print('{}'.format(bin(num)))
elif opção == 2:
    print('{}'.format(oct(num)))
elif opção == 3:
    print('{}'.format(hex(num)))
else:
    print('opção invalidada')
