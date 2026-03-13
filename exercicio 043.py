print('exercicio 043')
p = float(input('digite o peso: '))
a = float(input('digite altura: '))
imc = p/(a**2)
if imc < 18.5:
    print('muito abaixo')
elif imc > 18.4 and imc < 26:
    print('peso ideal')
elif imc > 25 and imc < 31:
    print('sobrepeso')
elif imc > 30 and imc < 41:
    print('obesidade')
elif imc > 40:
    print('obeso morbido')
