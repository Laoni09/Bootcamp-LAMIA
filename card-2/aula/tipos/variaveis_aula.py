# Estudo sobre o funcionamento de variáveis em Python

a = 3
b = 4.4

print(a + b)  # soma de int e float

# string com f string
texto = 'Sua idade é...'
idade = 23

# print(texto + str(idade))  # concatenação de string com int
print(f'{texto} {idade}')  # f string

# não existem constantes em Python, mas por convenção coloca-se em maiúsculo
PI = 3.14

# conversão do valor recebido pra float
raio = float(input('Informe o raio da circ? '))
area = PI * pow(raio, 2)

print(f'A área da circunferência é {area} m2')
