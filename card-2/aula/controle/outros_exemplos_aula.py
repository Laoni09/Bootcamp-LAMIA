pessoas = ['Gui', 'Rebeca']

adjs = ['Sapeca', 'Inteligente']

for p in pessoas:
    for a in adjs:
        print(f'{p} é {a}')

# laço vazio
for i in [1, 2, 3]:
    pass

# laço com continue e break (só printa os números pares de 1 a 10)
for i in range(1, 11):
    if i % 2:
        continue
    print(i, end=' ')

# printa os números de 1 a 10, mas para quando chega no 5
for i in range(1, 11):
    if i == 5:
        break
    print(i, end=' ')

print('Fim')