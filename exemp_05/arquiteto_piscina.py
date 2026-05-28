# O Arquiteto de Piscinas
# Cenário: Um arquiteto precisa calcular o volume de uma piscina cúbica para
# decidir a bomba de filtragem.
# Objetivo: Peça ao usuário (via input) o lado do cubo em metros
# e calcule o volume em litros.
# Fórmula do Volume: Lado^3
# Conversão: 1m^3 = 1000 litros.
# Saída esperada: "A piscina de lado "X"m suporta Y litros de água."


lado_input = input(" Digite o lado da piscina cúbica (metros): ")
lado = float(lado_input)

vol_m3 = lado ** 3
vol_litros = vol_m3 * 1000

print(f"\n A piscina de lado {lado}m suporta {vol_litros:.2F} litros de água! \n")

