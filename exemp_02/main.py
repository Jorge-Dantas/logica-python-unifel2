# PADRÃO DE NOMES
# O padrão do Python é SNAKE CASE. Para variáveis, funções e objetos (POO no futuro),
# usaremos sempre a SNAKE CASE.
# As únicas coisas com as quais vamos lidar bastante e não será assim é a
# classe e a constante, que deves ser PascalCase e UPPERCASE, respectivamente.

# SELF x CLS
# É SOBRE O OBJETO(INSTÂNCIA) OU SOBRE A CLASSE INTEIRA?

# MÉTODO INSTÂNCIA => SELF
# MÉTODO DA CLASSE => CLS



# TIPAGEM FORTE

salario = 5000
bonus_por_meta = "450"

# salario_final = salario + bonus_por_meta # ERRO AQUI, letra + número [TypeError]

# SOLUÇÃO: CONVERSÃO EXPLÍCITA -> casting
salario_final = salario + int(bonus_por_meta)

# MODO ANTIQUADO DE PRINTAR COM VARIÁVEIS
# print("\n\n O salário do funcionário é (COM CASTING): ", end="")
# print(salario_final)


# MODO MODER (INTERPOLAÇÃO DE STRING)
print(f"\n\n O salário do funcionário é (COM CASTING): {salario_final}")



print()
print("-" * 30)
print()