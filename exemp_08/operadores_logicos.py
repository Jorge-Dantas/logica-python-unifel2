print("-" * 30)
print()

# Curto-circuito
print(False and print("Conjunção diz oi!!")) # False, print nunca executa!
print(True or print("Disjunção diz olá!!")) # True, print nunca executa!

# ==, !=, >, <, >=, <= (retornam booleano)

# E: retorna o primeiro valor significativo FALSE que encontrar!!
# OR: retorna o primeiro valor significativo TRUE que encontrar!!

# Retorna o último valor se não encontrar um valor significativo (Truthy).



print("-" * 30)
print()

# O PYTHON SENDO UM COMPARADOR
resultado = 50 > 5 # True
print(f"\n Resultado: {resultado} \n") # True



print("-" * 30)
print()

# Ex. lógico 1
nome_user = "" # Falsy
login = nome_user or "Visitante"
print(f" Login: {login} \n") # Visitante



print("-" * 30)
print()

# Ex. lógico 2
user_ativo = True
permissao_admin = "Acesso total" # Truthy
status = user_ativo and permissao_admin # Acesso total

print("\n Status do usuário: {status} \n") # Acesso total


print("-" * 30)
print()


# Ex. lógico 3
cupom_desconto = 0 # False!
desconto_padrao = 5.00

valor_desconto = cupom_desconto or desconto_padrao

print(f" Desconto aplicado: {valor_desconto} \n") # 5.00


print("-" * 30)
print()


# Ex. lógico 4
erro_sistema = "Falha no banco de dados Oracle"
log = erro_sistema or "Sistema operando normalmente" # CURTO-CIRCUITO!!
print (f"\n LOG: {log}")


print("-" * 30)
print()


# Ex. lógico 5
resultado_conexao = "Conexão estabelecida (OK)" and 0 and "Dados Recebidos!"
print(f" Resultado da conexão: {resultado_conexao} \n") # 0


print("-" * 30)
print()


# Ex. lógico 6
config_server = ""
server_padrao = "192.168.0.1"
server_ativo = config_server or server_padrao

print (f"\n Server iniciado com sucesso! IP: {server_ativo} \n") # 192.168.0.1




print("-" * 30)
print()


print("-" * 30)
print()