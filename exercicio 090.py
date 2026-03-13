planilha = {}
planilha['nome'] = str(input('digite o nome: '))
planilha['media'] = float(input(f'digite a media do aluno {planilha["nome"]}: '))
if planilha['media'] >= 7:
    planilha['situação'] = 'aluno aprovado'
elif 5 <= planilha['media'] < 7:
    planilha['situação'] = 'aluno em recuperação'
else:
    planilha['situação'] = 'aluno reprovado'

print(planilha)
       
