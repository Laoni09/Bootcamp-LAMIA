def incrementar_produto(estoque, nome, quantidade):
    for p in estoque:
        if p.nome == nome:
            p.quantidade += quantidade
            print('Quantidade atualizada com sucesso!')
            break
    else:
        print('Produto não encontrado!')