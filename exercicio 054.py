from datetime import date
at = date.today().year
totma = 0
totme = 0
for p in range(1, 8):
    n = int(input('em que ano essa pessoa nasceu: '))
    i = at - n
    if i >= 21:
        totma += 1
    else:
       totme += 1
print('{} pessoas de menor'.format(totme))
print('{} pessoas de maior'.format(totma))
