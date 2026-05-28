# O Checkout do Hotel (Módulo e Divisão Inteira)
# Cenário: Um hotel cobra por diárias de 24 horas.
# Um hóspede ficou 80 horas no hotel.
# Objetivo: Transforme essas horas em "Dias"
# e "Horas restantes" para o extrato.

# Saída esperada: "O hóspede ficou X dias e Y horas."

hs_totais = 80

dias = hs_totais // 24 # Dias
hs_restantes = hs_totais % 24 # Horas restantes

print("\n EXTRADO DO HOTEL: ")
print(f"O hóspede ficou {dias} dias e {hs_restantes} horas. \n\n")

