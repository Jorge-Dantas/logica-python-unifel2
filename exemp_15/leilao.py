# O simulador de leilão (lances até o martelo bater)

maior_lance = 0.0
lance_ativo = True

print()
print("-" * 46)
print(" -----    LEILÃO DE ARTE UNIFEL 1.0     ----- ")
print("-" * 46)

while lance_ativo:
    novo_lance = float(input("\n Digite o lance (0 para encerrar): "))

    if novo_lance == 0:
        lance_ativo = False # Condição de parada!
        break       # Saída imediata do while!

    if novo_lance > maior_lance:
        maior_lance = novo_lance
        print(f"\n Novo recorde: Maior lance foi {maior_lance} \n")
    else:
        print("\n Lance ignorado (menor que o maior lance atual) \n")

print()
# Lotes de artes disponíveis
print("\n -----    RESUMO DE LOTES DE ARTES DISPONÍVEIS     ----- \n")
for lote in range(101,106):
    print(f" Lote #{lote}: Disponível para o próximo leilão!")

print()