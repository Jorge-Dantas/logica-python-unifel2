# Analisador de Triângulos:
# Receba três lados (A, B e C) de um possível triângulo.
# Determine se eles podem formar um triângulo e,
# em caso positivo, defina a sua classificação
# (se ele é Equilátero, Isósceles ou Escaleno).

# Regra de Existência:
# Um triângulo só existe se a soma de dois lados
# for SEMPRE maior que o terceiro lado
# (independente de quais lados estamos verificando).
# Se (e somente se) o triângulo existir,
# classificar o tipo com base na igualdade dos lados.
# Equilátero: Todos os 3 lados são iguais.
# Isósceles: Apenas 2 lados são iguais.
# Escaleno: Todos os 3 lados são diferentes.

# OBS: Lados de um triângulo jamais podem
# ser 0 ou números negativos!!!



print("\n" + "=" * 38)
print(" ANALISADOR DE TRIÂNGULOS UNIFEL 1.0 ")
print("=" * 38 + "\n")


a = float(input(" Digite o lado A: "))
b = float(input(" Digite o lado B: "))
c = float(input(" Digite o lado C: "))

# Lado maior que 0
if a > 0 and b > 0 and c > 0:

    # Um lado não é maior que 2 juntos
    if (a + b > c) and (a + c > b) and (b + c > a):
        print(" É um triângulo válido! Classificação: ", end="")

        if a == b == c:
            print(" EQUILÁTERO! ")
        elif a == b or a == c or b == c:
            print(" ISÓCELES! ")
        else:
            print(" ESCALENO! ")
    else:
        print(" Os lados informados NÃO podem formar um triângulo! ")
        print(" MOTIVO: A soma de 2 dos lados deve ser maior que o terceiro! ")


else:
    print("ERRO: Não existe triângulos com lados zero (0) ou negativos! \n\n")