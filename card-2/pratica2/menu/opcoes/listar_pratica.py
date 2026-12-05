def listar_produtos(estoque):
    for p in estoque:
                print(f"Nome: {p.nome}, Preço: {p.preco}, Quantidade: {p.quantidade}")