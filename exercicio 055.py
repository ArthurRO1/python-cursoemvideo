meno = 0
maio = 0
for pess in range(1, 8):
    p = float(input('qual o peso da {} pessoa: '.format(pess)))
    if pess == 1:
        maio = p
        meno = p
    else:
        if p > maio:
            maio = p
        if p < meno:
            meno = p
print('maior {} menor {}'.format(maio, meno))
        
