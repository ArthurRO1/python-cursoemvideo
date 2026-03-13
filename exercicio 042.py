print('='*4, 'exercicio 041', '='*4)
ide = int(input('digite a idade do atleta: '))
if ide < 10:
    print('mirin')
elif ide > 9 and ide < 15:
    print('infantil')
elif ide < 20 and ide > 14 :
    print('junior')
elif ide == 20:
    print('senior')
elif ide > 20:
    print('master')
