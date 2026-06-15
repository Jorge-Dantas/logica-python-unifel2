# Simulador de ATM (Caixa Eletrônico): Peça um valor de saque.
# Verifique se o valor é múltiplo de 10 (operador).
# Se for, use a estrutura apropriada para simular a entrega de notas;
# se não for, avise que a máquina só possui notas de 10, 20 e 50.
# OBS: Emitir o aviso
# "Saque de alto valor: Verifique o limite diário."
#  caso o saque seja MAIOR QUE 500.

print("\n" + "=" * 28)
print(" ATM UNIFEL BANK 1.0 ")
print("=" * 28 + "\n")

valor = float(input(" Qual o valor do saque?? (notas disponíveis: R$ 10 | R$ 20 | R$ 50): "))

if valor % 10 == 0 and valor > 0:
    
    notas_50 = valor // 50
    resto = valor % 50

    notas_20 = resto // 20
    resto = resto % 20

    notas_10 = resto // 10

    match valor:
        case 10 | 20 | 50:
            print(f"\n Entregando 1 nota de R$ {valor:.2f}... \n\n")

        case _ if valor > 500:
            print("\n Saque de alto valor: Verifique o limite diário. \n\n") 
            print(f"\n Processando o saque de valor: R$ {valor:.2f} \n\n") 
            if notas_50: print(f" - {notas_50} nota(s) de R$ 50,00")
            if notas_20: print(f" - {notas_20} nota(s) de R$ 20,00")
            if notas_10: print(f" - {notas_10} nota(s) de R$ 10,00")

        case _: # Isso é o ELSE do match-case!!
            print(f"\n Processando o saque de valor: R$ {valor} \n\n") 
            if notas_50: print(f" - {notas_50} nota(s) de R$ 50,00")
            if notas_20: print(f" - {notas_20} nota(s) de R$ 20,00")
            if notas_10: print(f" - {notas_10} nota(s) de R$ 10,00")
    
else:
    print("\n [ERRO] Valor inválido! \n O valor do saque deve ser maior que zero! ")
    print("\n Esse ATM só tem notas de R$ 10, R$ 20 e R$ 50! \n")