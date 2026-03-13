f = input('digite uma frase: ').strip().upper()
p = f.split()
j = ''.join(p)
i = ''
for l in range(len(j) -1, -1, -1):
    i += j[l]
print(j, i)
if j == i:
    print('palindromo')
else:
    print('não é palindromo')
