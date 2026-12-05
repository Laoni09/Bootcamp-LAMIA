from functools import reduce

# funções lambda = funções anonimas
# serve pra criar funções pequenas e simples
# que podem ser passadas como parametros para outras funções

alunos = [
    {'nome': 'João', 'nota': 8.5},
    {'nome': 'Maria', 'nota': 9.0},
    {'nome': 'Pedro', 'nota': 7.5},
    {'nome': 'Ana', 'nota': 8.0},
    {'nome': 'Carlos', 'nota': 8.5}
]

somar = lambda a, b: a + b

#list comprehension cria uma lista a partir de controles
alunos_aprovados = [aluno for aluno in alunos if aluno['nota'] >= 8.0]
notas_alunos_aprovados = [aluno['nota'] for aluno in alunos_aprovados]
# tive que converte pra list pq não estava funcionando sem
total = reduce(somar, notas_alunos_aprovados, 0)

print(notas_alunos_aprovados)
print(total)

print(total / len(alunos_aprovados))

