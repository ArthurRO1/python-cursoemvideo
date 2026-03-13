pessoa = {}
galera = []
s = m = 0
while True:
    pessoa.clear()
    pessoa['nome'] = str(input('nome: '))
    while True:
        pessoa['sexo'] = str(input('sexo: [M/F] ')).upper()[0]
        if pessoa['sexo'] in 'MF':
            break
        print('erro. use apenas m ou f')
    pessoa['idade'] = int(input('idade: '))
    s += pessoa['idade']
    galera.append(pessoa.copy())
    while True:
        r = str(input('deseja continuar ? [S/N] ')).upper()[0]
        if r in 'SN':
            break
        print('erro! responda com s ou n')
    if r == 'N':
        break

print(f'ao todo temos {len(galera)}')
m = s / len(galera)
print(f'a media de idade é de {m:5.2f} anos.')
print('as mulheres cadastradas foram')
for p in galera:
    if p['sexo'] in 'Ff':
        print(f'{p["nome"]} ', end=' ')
print()
print('lista de pessoas acima da media de idade: ')
for p in galera:
    if p['idade'] >= m:
        print('   ', end=' ')
        for k, v in p.items():
            print(f'{k} = {v}; ', end=' ')
        print()
    

    
