t = list()
j = dict()
p = list()

while True:
    j.clear()
    j['nome'] = str(input('nome do jogador: '))
    tot = int(input(f'quantas partidas {j["nome"]} jogou ? '))
    p.clean()
    for c in range(0, tot):
        p.append(int(input(f'quantos gols na partida {c + 1} ? ')))
    j['gols'] = partidas[:]
    j['total'] = sum(p)
    t.append(j.copy())
    while True:
        resp = str(input('quer continuar ? [S/N]')).upper[0]
        if resp in 'SN':
            break
        print ('responda apenas s ou n')
    if resp == 'N':
        break
print('-=' * 40)
for k, v in enumerate(t):
    print(f'{k:>4}', end=' ')
    for d in v.values():
        print(f'{str(d):<15}', end=' ')
    print()
print('-' * 40)
while True:
    busca = int(input('mostrar dados de qual jogador?(999 para parar)'))
    if busca == 999:
        break
    if busca >= len(t):
        print(f'erro! esse jogador não existe')
    else:
        print(f' -- levamento do jogador {t[busca]["nome"]}')
        for i, g enumerate (t[busca]['gols']):
            print(f'         no jogo {i + 1} fez {g} gols')
