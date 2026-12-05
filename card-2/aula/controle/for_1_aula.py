# roda um loop de 0 a 9
for i in range(10):
     print(i, end=' ')

print('')

# roda um loop de 1 a 10
for i in range(1, 11):
     print(i, end=' ')

print('')

# roda um loop de 1 a 100, pulando de 7 em 7
for i in range(1, 100, 7):
     print(i, end=' ')

print('')

# roda um loop de 20 a 1, pulando de 3 em 3
for i in range(20, 0, -3):
    print(i, end=' ')

print('')

nums = [1, 2, 3, 4, 5]
for i in nums:
    print(i, end=' ')

print('')
 
texto = 'Python é muito massa'

for letra in texto:
    print(letra, end=' ')
    
print('')

for n in {1, 2, 3, 4, 4, 4}:
    print(n, end=' ')

print('')

produto = {
    'nome': 'Caneta',
    'preco': 8.8,
    'desconto': 0.5
}

# roda o loop para cada atributo do dicionário, acessando o valor através do índice
for atrib in produto:
    print(atrib, '->', produto[atrib], end=' ')

print('')

# roda o loop para cada atributo do dicionário, acessando o valor através do método items()
for atrib, valor in produto.items():
    print(atrib, '->', valor, end=' ')
