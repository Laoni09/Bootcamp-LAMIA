def remover_produto(estoque, nome):
    for p in estoque:
                if p.nome == nome:
                    estoque.remove(p)
                    print('Produto removido com sucesso!')
                    break
    else:
        print('Produto não encontrado!')