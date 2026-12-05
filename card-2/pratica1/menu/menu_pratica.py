estoque = [{'nome': 'Produto 1', 'preco': 10.0, 'quantidade': 5}, {'nome': 'Produto 2', 'preco': 20.0, 'quantidade': 10}]

while True:
    print('1 - Cadastrar produto')
    print('2 - Incrementar quantidade de produto')
    print('3 - Listar produtos')
    print('4 - Buscar produto')
    print('5 - Remover produto')
    print('6 - Sair')

    opcao = input('Escolha uma opção: ')

    if opcao == '1':
        # cadastrar produto
        # capturar os dados do produto e adicionar produto à lista pelo método append
        produto = input('Digite o nome do produto: ')
        preco = float(input('Digite o preço do produto: '))
        quantidade = int(input('Digite a quantidade do produto: '))
        estoque.append({'nome': produto, 'preco': preco, 'quantidade': quantidade})

    # itera pelos produto e verifica se ele já existe
        if produto in [p['nome'] for p in estoque]:
            print('Produto já cadastrado!')

    # impressão
        print('Produto cadastrado com sucesso!')
        pass
    
    elif opcao == '2':
        # incrementar a quantidade de um produto existente
        produto = input('Digite o nome do produto: ')
        quantidade = int(input('Digite a quantidade a ser incrementada: '))

        for p in estoque:
            if p['nome'] == produto:
                p['quantidade'] += quantidade
                print('Quantidade atualizada com sucesso!')
                break
        else:
            print('Produto não encontrado!')

    elif opcao == '3':
        # listar produtos
        for p in estoque:
            print(f"Nome: {p['nome']}, Preço: {p['preco']}, Quantidade: {p['quantidade']}")
        pass
    elif opcao == '4':
        # buscar produto
        produto = input('Digite o nome do produto: ')
        for p in estoque:
            if p['nome'] == produto:
                print(f"Nome: {p['nome']}, Preço: {p['preco']}, Quantidade: {p['quantidade']}")
                break
        else:
            print('Produto não encontrado!')
        pass

    elif opcao == '5':
        # remover produto
        produto = input('Digite o nome do produto: ')
        for p in estoque:
            if p['nome'] == produto:
                estoque.remove(p)
                print('Produto removido com sucesso!')
                break
        else:
            print('Produto não encontrado!')
        pass

    elif opcao == '6':
        break

    else:
        print('Opção inválida!') 