class Produto:
    # inicializa os dados no objeto
    def __init__(self, nome, preco=1.99, desc=0.0):
        # convenção de atributos privados __nome, __preco, __desc
        self.__nome = nome
        self.__preco = preco
        self.__desc = desc

    @property
    def nome(self):
        return self.__nome
    
    # acessa como um atributo msm sendo um método
    @property
    def preco(self):
        return self.__preco

    @preco.setter
    def preco(self, novo_preco):
        if novo_preco > 0:
            self.__preco = novo_preco

    @property
    def desc(self):
        return self.__desc

    # acessa como um atributo msm sendo um método
    @property
    def preco_final(self):
        return (1 - self.desc) * self.preco

p1 = Produto('Caneta', 5.99, 0.15)
p2 = Produto('Caderno', 15.99, 0.25)

p1.preco = 6.99
p2.preco = 16.99

print(p1.nome, p1.preco, p1.desc, p1.preco_final)
print(p2.nome, p2.preco, p2.desc, p2.preco_final)
