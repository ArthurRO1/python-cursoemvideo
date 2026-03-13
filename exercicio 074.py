from random import randint
n = (randint(1, 10), randint(1, 10), randint(1,10), randint(1, 10), randint(1, 10))
for c in n:
    print(f'{c} ', end=' ')   
print(f'\no maior numero foi {max(n)}')
print(f'o menor numero foi {min(n)}')
