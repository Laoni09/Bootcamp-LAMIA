total = 0
qtde = 0
nota = 0

# roda até que o usuário digite -1, que é a condição de parada
while nota != -1:
    nota = float(input('Informe a nota ou -1 para sair: '))
    if nota != -1:
        qtde += 1
        total += nota

print(f'A média da turma é {total / qtde}')