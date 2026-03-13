def voto(ano):
    from datetime import date
    atual = date.today().year
    idade = atual - ano
    if idade < 16:
        return f'com {idade} anos: não vota'
    elif 16 <= idade < 18 or idade > 65:
        return f'com {idade} anos: voto opcional'
    else:
        18 < idade > 65
        return f'com {idade} anos: voto obrigatorio'


print(voto(2006))
