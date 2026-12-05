#define o interpretador do python (no caso do vídeo é python3 mas pra mim python é suficiente)
#!python

# print('Bem vindo!')

# # importar pacotes e subpacotes
# import pacote.sub.arquivo_aula

# # demonstra os pacotes da main vs pacote/sub/arquivo.py
# print(__name__)
# print(__package__)

# # comentário em python (também pode ser uma string), bem como #
# x = """
# import pacote.sub.arquivo_aula
# """

# print(x)

# # importando variáveis de outro arquivo
# from tipos import variaveis_aula, basicos_aula

# import tipos.lista_aula

# import tipos.tuplas_aula

# from funcoes import basico

# basico.saudacao()

# basico.saudacao('João', idade = 25)

# print(basico.soma_e_multi(x=10, a=2, b=3))

# from funcoes import args

# s = args.soma(1, 2, 3, 7, 8, 9, 10)
# print(s)

# print(args.resultado_final(nome='Ana', nota=6.5))

from funcoes import funcional

funcional.somar(3, 4)