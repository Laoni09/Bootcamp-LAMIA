class Carro:
    def __init__(self):
        self.__velocidade = 0

    @property
    def velocidade(self):
        return self.__velocidade

    def acelerar(self):
        self.__velocidade += 5
        return self.__velocidade

    def frear(self):
        self.__velocidade -= 5
        return self.__velocidade

class Gol(Carro):
    pass

# duas vezes mais rapido
# a função super() chama o método da classe pai
class Jetta(Carro):
    def acelerar(self):
        super().acelerar()
        return super().acelerar()

c1 = Jetta()
print(c1.acelerar())
print(c1.acelerar())
print(c1.acelerar())
print(c1.frear())
print(c1.frear())
print(c1.frear())
