# tuplas são imutáveis, não podem ser alteradas após a criação
nomes = ('Ana', 'Bia', 'Gui', 'Leo', 'Ana')

print('Bia' in nomes) # True   

print(nomes[0])
# printa 'Bia', 'Gui'
print(nomes[1:3])
# printa 'Bia', 'Gui', 'Leo'
print(nomes[1:-1])
print(nomes[2:])
print(nomes[:-2])

x = ('Bia')
print(type(x)) # string

print(len(nomes))
print(type(nomes))
print(nomes)