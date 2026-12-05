def soma(a, b):
    return a + b
 
somar = soma
print(somar(3, 4))

# passando uma função como parâmetro para outra função e executando
def operacao_binaria(fn, op1, op2):
    return fn(op1, op2)

resultado = operacao_binaria(soma, 13, 48)
print(resultado)


# execução final tardia
def soma_parcial(a):
    # processamento pesado 1 - 10s
    # processamento pesado 2 - 10s
    # processamento pesado 3 - 40s
    def concluir_soma(b):
        return a + b
    return concluir_soma

fn = soma_parcial(10)
resultado_final = fn(5)
print(resultado_final)