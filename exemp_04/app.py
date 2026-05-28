from decimal import Decimal

# Operadores Básicos
print(f"Soma: 10 + 3 = {10 + 3}") # 13
print(f"Potência: 2^3 = {2 ** 3}") # 8
print(f"Divisão Float: 10 / 3 = {10 / 3}") # 3.33....
print(f"Divisão Inteira (Truncada): 10 // 3 = {10 // 3}") # 3
print(f"Resto da Divisão (Módulo): 10 % 3 = {10 % 3}") # 1

print("-" * 30) # Vai imprimir "-" 30 vezes, permitido!

valor1 = 0.8
valor2 = 0.3
print(f"FLOAT: 0.8 + 0.3 = {valor1 + valor2:.17f} \n")

valor1 = Decimal('0.8')
valor2 = Decimal('0.3')
print(f"DECIMAL: {valor1 + valor2} \n\n")