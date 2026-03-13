print('='*4, 'exercicio 015', '='*4)
print('alguel de carro')
d = int(input('quantos dia ficou com o carro: '))
km = float(input('quantos km andou: '))
v = (km*0.15)+(d*60)

print('como rodou {}km e ficou com o carro {} dias, tera que pagar R${:.2f}'.format(km, d, v))
