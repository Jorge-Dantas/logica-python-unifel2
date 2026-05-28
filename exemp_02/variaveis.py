print("\n EVITE VARIÁVEIS SOLTAS SEM NEXO: ")
a = 40
# STACK -> A *-> HEAP -> END(40)
print(a)


a = 50
# STACK -> A *-> HEAP -> END(50)
print(a)

print("\n\n BOA PRÁTICA DE PROGRAMAÇÃO: \n")

limite_velocidade = 80
print(" Variável limite_velocidade: ", end="")
print( limite_velocidade)
print()

nome_motorista = "Emanuel"
print(" Variável: nome_motorista: ", end="")
print(nome_motorista)

print()
print("-" * 30)
print("\n")


# CONSTANTES (convenção do mercado)

PI = 3.14
IP_SERVER = "10.0.1.72"

print("\n")
print("PRINT DO PI ORIGINAL: ", end="")
print(PI)

PI = 50

print("\n")
print("PRINT DO PI DEPOIS DA ALTERAÇÃO (FUNCIONOU❌): ", end="")
print(PI)

print()
print("-" * 30)


