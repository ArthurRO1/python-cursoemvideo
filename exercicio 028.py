from random import randint
computador = randint(0, 5)
jogador = int(input('em q numero eu pensei? '))#jogador tenta adivinhar
if jogador == computador:
    print('parabens vc acertou')
else:
    print('errou')
