# O Ingresso do Festival
# Cenário: Você está organizando um festival de música. 
# Um cliente quer comprar 4 ingressos do setor VIP.
# Objetivo: Calcule o valor total da compra e exiba um 
# recibo organizado.
# Preço VIP: R$ 450.00
# Taxa de conveniência por ingresso: R$ 35.00
# Saída esperada:
# Um cabeçalho com "-" * 30, o subtotal, a taxa total e o valor final.

preco_vip = 450.00
taxa_conveniencia = 35.00
qtd_ingresso = 4

sub_total = preco_vip * qtd_ingresso
taxa_total = taxa_conveniencia * qtd_ingresso
valor_final = sub_total + taxa_total

# RECIBO ORGANIZADO
print("-" * 30)
print(f" {'RECIBO DE COMPRA':^30}") # ^ Centraliza, e 30 é a largura do campo
print("-" * 30)
print()
print(f" SUBTOTAL: R$ {sub_total:<8.2f} ")
print(f" TAXA: R$ {taxa_total:<8.2f} ")
print()
print("-" * 30)
print(f" VALOR TOTAL: R$ {valor_final:<8.2f} ")
print("-" * 30)
print()