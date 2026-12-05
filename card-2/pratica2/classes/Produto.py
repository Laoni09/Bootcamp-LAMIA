class Produto:
    # inicializa os dados no objeto
    def __init__(self, nome, preco=1.99, quantidade=0, desc=0.0):
        # convenção de atributos privados __nome, __preco, __desc
        self.__nome = nome
        self.__preco = preco
        self.__quantidade = quantidade
        self.__desc = desc

    @property
    def nome(self):
        return self.__nome
    
    # acessa como um atributo msm sendo um método
    @property
    def preco(self):
        return self.__preco
    
    @property
    def quantidade(self):
        return self.__quantidade

    @quantidade.setter
    def quantidade(self, nova_quantidade):
        if nova_quantidade >= 0:
            self.__quantidade = nova_quantidade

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