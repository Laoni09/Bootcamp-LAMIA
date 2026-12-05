from classes.Produto import Produto
from menu.opcoes.cadastrar_pratica import cadastrar_produto
from menu.opcoes.incrementar_pratica import incrementar_produto
from menu.opcoes.listar_pratica import listar_produtos
from menu.opcoes.buscar_pratica import buscar_produto
from menu.opcoes.remover_pratica import remover_produto

# Faz a mesma coisa que a prática 1, mas com funções e objetos

estoque = [
    Produto('Produto 1', 10.0, 5),
    Produto('Produto 2', 20.0, 10)
]

while True:
    print('1 - Cadastrar produto')
    print('2 - Incrementar quantidade de produto')
    print('3 - Listar produtos')
    print('4 - Buscar produto')
    print('5 - Remover produto')
    print('6 - Sair')

    opcao = input('Escolha uma opção: ')

    if opcao == '1':
        # cadastrar produto com a função cadastrar_produto
        nome = input('Digite o nome do produto: ')
        preco = float(input('Digite o preço do produto: '))
        quantidade = int(input('Digite a quantidade do produto: '))
        cadastrar_produto(estoque, nome, preco, quantidade)
    
    elif opcao == '2':
        # incrementar a quantidade de um produto existente
        nome = input('Digite o nome do produto: ')
        quantidade = int(input('Digite a quantidade a ser incrementada: '))

        incrementar_produto(estoque, nome, quantidade)

    elif opcao == '3':
        # listar produtos
        listar_produtos(estoque)
        
    
    elif opcao == '4':
        # buscar produto
        nome = input('Digite o nome do produto: ')

        buscar_produto(estoque, nome)

    elif opcao == '5':
        # remover produto
        nome = input('Digite o nome do produto: ')

        remover_produto(estoque, nome)
        
    elif opcao == '6':
        break

    else:
        print('Opção inválida!') 