cadastroj = {}
partidas = []
cadastroj['nome'] = str(input('nome do jogador: '))
tot = int(input('quantidade de partidas: '))
for c in range(0, tot):
    partidas.append(int(input(f'quantos gols foram feitos na partida {c}? ')))
cadastroj['gols'] = partidas[:]
cadastroj['tot'] = sum(partidas)
print(cadastroj)
print('-=' * 30)
for k, v in cadastroj.items():
    print(f'campo {k} tem o valor {v}')
print('-=' * 30)
print(f'o jogador {cadastroj["nome"]} fez {cadastroj["gols"]} em {len(cadastroj["gols"])} partidas')

