class Contador:
    contador = 0 # atributo de classe

    # classmethod é um método que não precisa de instância pra ser chamado
    @classmethod
    def inc(cls):
        cls.contador += 1
        return cls.contador

    @classmethod
    def dec(cls):
        cls.contador -= 1
        return cls.contador
        

print(Contador.inc())
print(Contador.inc())
print(Contador.dec())
print(Contador.dec())
print(Contador.contador)