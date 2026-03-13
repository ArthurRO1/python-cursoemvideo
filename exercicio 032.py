from datetime import date 
a = int(input('em que ano nos estamos? '))
if a == 0:
    a = date.today().year
if a % 4 == 0 and a % 100 != 0 or a % 400 == 0:
    print('esse ano {} é bissexto'.format(a))
else:
    print('ano comum')
