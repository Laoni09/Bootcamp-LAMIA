def saudacao(nome = 'Pessoa', idade = 20):
    print(f"Bom dia {nome}!\n você nem parece ter {idade} anos.")


def soma_e_multi(a, b, x):
    return a + b * x

# só executa se este arquivo for executado por aqui mesmo, não importado
if __name__ == '__main__':
    saudacao('Ana', idade = 30)
