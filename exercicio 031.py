p = float(input('quantos km ?'))
if p < 200:
    d = p*0.50
    print('a passagens vai custar: {}'.format(d))
else:
    d = p*0.45
    print('vai ter promoção e vai pagar {}'.format(d))
