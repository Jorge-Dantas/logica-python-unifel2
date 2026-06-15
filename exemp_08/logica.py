# Aprovação de crédito (Renda, Nome Limpo, Fiador e Idade)

# Regra 1 (Saúde Financeira): O cliente deve ter renda a partir de R$ 3.000,00
# E o nome deve estar limpo (não negativado).

# Regra 2 (Garantia Alternativa): Se o cliente não passar na Regra 1,
# ele ainda pode ser aprovado se tiver um Fiador.

# Regra 3 (Restrição Etária): Em qualquer um dos casos acima,
# o cliente NÃO pode ter menos de 18 anos e maior que 64.
from decimal import Decimal

print("\n" + "-" * 32)
print("---    SISTEMA DE CRÉDITO    ---")
print("---   Lógica Python 2026.5   ---")
print("-" * 32)

# ENTRADAS
renda = Decimal(input("\n Digite a renda mensal: "))
tem_fiador = input(" Tem fiador? (s/n) ").lower() == "s" # S ou s = TRUE
tem_nome_limpo = input(" Tem nome limpo? (s/n) ").lower() == "s" # S ou s = TRUE
idade = int(input( " Qual a idade do cliente? "))

criterio_financeiro = (renda >= 3000 and tem_nome_limpo) or tem_fiador

criterio_idade = 18 <= idade < 65
# Poderia ser assim:
# criterio_idade = not (idade < 18 or idade > 65)

foi_aprovado = criterio_financeiro and criterio_idade

print("\n" + "-" * 30)
print(f" FICHA APROVADA: {foi_aprovado}")
print("-" * 30 + "\n")

# Curto-circuito (avançado)
msg_status = foi_aprovado and "\n PARABÉNS, CRÉDITO APROVADO!! \n" or "\n NEGADO, tente novamente após 3 meses!"
print(f" Resultado da análise: {msg_status}")

# A solução acima poderia ser usada com lista (opcional avançado)
# OBS: 0 = False e 1 = True
resposta = ["\n\n NEGADO, tente novamente daqui 1 mês! \n\n", "\n PARABÉNS, CRÉDITO APROVADO!! \n\n"]
print(f" Resultado da análise: {resposta[foi_aprovado]}") # resposta[0] = false ou resposta[1] = true









# A) Qual a saída do comando print(10 > 5 and 2 < 3)?

# B) O que o Python imprime em print(not True or False)?

# C) Analise: print("" or "Backup"). Qual o valor exibido?

# D) Qual o resultado de print(5 < 10 < 20)?

# E) O que acontece se rodarmos print(False and print("Olá"))?

# F) Qual destes valores é considerado Truthy? (a: 0, b: 0.0, c: " ", d: [])

# G) Qual a ordem correta de precedência (do primeiro para o último)?

# H) O que resulta a comparação print("5" == 5)?

# I) Na expressão True or False and False, qual o resultado final?

# J) Se idade = 20, o que retorna print(18 <= idade <= 30)?
