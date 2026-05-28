# A Herança Dividida
# Cenário: Um investidor deixou 1.000 barras de ouro para 7 herdeiros.
# O que não puder ser dividido igualmente (a sobra) deve ser doado para um museu.
# Objetivo: Calcule quantas barras cada herdeiro recebe e quantas barras serão doadas.

# Saída esperada: "Herdeiros: X barras cada. Museu: Y barras."

total_barras = 1000
herdeiros = 7

barras_por_herdeiro = total_barras // herdeiros
doacao_museu = total_barras % herdeiros


print("\n" + "-" * 30)
print(f" {'RESULTADO DA PARTILHA':^30} ")
print("-" * 30 + "\n")
print(f" HERDEIROS: {barras_por_herdeiro} barras de cada. ")
print(f" MUSEU: {doacao_museu} barras (resto). \n")
print("-" * 30 + "\n")
