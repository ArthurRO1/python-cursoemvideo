def ficha(jog='<desconhecidos>', gol=0):
    print(f'o jogador {jog} fez {gol} gols no campeonato')

#programa principal
n = str(input('nome jogador: '))
g = str(input('numero de gols: '))
if g.isnumeric():
    g = int(g)
else:
    g = 0
if n.strip() == ' ':
    ficha(gol=g)
else:
    ficha(n, g)
