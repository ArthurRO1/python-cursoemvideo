#mat1 = [[], [], []]
#mat2 = [[], [], []]
#mat3 = [[], [], []]
#mat1[0].append(int(input('digite valor pra matriz: ')))
#mat1[1].append(int(input('digite valor pra matriz: ')))
#mat1[2].append(int(input('digite valor pra matriz: ')))
#mat2[0].append(int(input('digite valor pra matriz: ')))
#mat2[1].append(int(input('digite valor pra matriz: ')))
#mat2[2].append(int(input('digite valor pra matriz: ')))
#mat3[0].append(int(input('digite valor pra matriz: ')))
#mat3[1].append(int(input('digite valor pra matriz: ')))
#mat3[2].append(int(input('digite valor pra matriz: ')))
#print(mat1)
#print(mat2)
#print(mat3)
m = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
sp = m2 = s2c = 0
for l in range(0, 3):
    for c in range(0, 3):
        m[l][c] = int(input(f'digte um valor para [{l}, {c}]: '))
print('=' * 30)
for l in range(0, 3):
    for c in range(0, 3):
        print(f'[{m[l][c]:^5}]', end= ' ')
        if m[l][c] % 2 == 0:
            sp += m[l][c]
    print()
print(m)
print(sp)
for l in range(0, 3):
    s2c += m[l][2]
print(s2c)
for l in range(0, 3):
    m2 += m[2][c]
print(m2)
               
            
    
    
    
    
