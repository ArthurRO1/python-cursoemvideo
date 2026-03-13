v = float(input('qual a velocidade do carro? '))
if v > 100:
    print('acima do limite, vai levar multa')
    multa = ((v-100)*7)
    print('R$ {}'.format(multa))
print('dirija sempre em segurança')
