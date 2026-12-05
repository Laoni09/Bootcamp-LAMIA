from functools import reduce

notas = [6.4, 7.2, 8.5, 9.1]

# passa um delta para a função somar_nota
# que retorna uma função calc 
# que recebe uma nota e retorna a nota + delta
def somar_nota(delta):
    def calc(nota):
        return nota + delta
    return calc

# map converte uma lista em outra lista, só que mapeando as informações de uma lista para outra
notas_finais = list(map(somar_nota(1.5), notas))
print(notas_finais)

# reduce reduz uma lista a um único valor, 
# aplicando uma função de dois argumentos à lista
def somar(a, b):
    return a + b

total = reduce(somar, notas)
print(total)


# incremente 1.5 nas notas
# for i, nota in enumerate(notas):
#     notas[i] = nota + 1.5

# print(notas)

# for i in range(len(notas)):
#     notas[i] = notas[i] + 1.5

# print(notas)


