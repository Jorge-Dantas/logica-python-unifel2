print("-" * 30)
print()

nome = "Jorge"
print(f" ENDEREÇO 'JORGE' : {id(nome)}")


nome = "Marlin"
print(f" ENDEREÇO 'MARLIN' : {id(nome)}")

print("-" * 30)
print()

print(type(nome))
print()
print(f"\n  Meu nome é: {nome} \n\n")



print("-" * 30)
print("ENTENDENDO CONVERSÕES E CASTING NO PYTHON \n\n")
print(int("10") + 5)    # 15 INTEIRO. Texto virou int, casting
print(str(10) + "5")    # "105". INTEIRO que virou STRING

print("A" * 3)          # "AAA". Sobrecarga de operador *
print([1,2] * 2)        # Lista -> Sobrecarga de operador * [1,2,1,2]
print((10,20) * 2)      # Tupla  -> Sobrecarga de operador * (10,20,10,20)

print("3" * 3)      # "333" Cuidado, não será 9!!

# OPERADOR DE PERTENCIMENTO IN, NOT IN, CONTAINS, IS, EQUALS, >, <, >=, <=, ==, not, or, and
print("a" in "Banana") # TRUE -> VERDADEIRO!
print(2 in [1,2,3])     # TRUE -> VERDADEIRO!

print("acabate" * 2.5)      # ERRO (2.5, tem que ser INT)
print("a" - "b")            # ERRO (SUBTRAÇÃO DE STRING)
print("Idade: " + 30)       # ERRO (typeerror)


print()

print()




print("-" * 30)
print()
# Exemplo 1: Carrinho de Compras (Troca de Identificador por Valor)

# item = "Smartphone"
# print(f"Item no carrinho: {item} ({type(item)})")
# item = 1899.90 
# print(f"Item no carrinho: {item} ({type(item)})")
# print(item.upper())

# QUIZ 1: Se após esse código eu tentar fazer print(item.upper()), o que acontece?
# a) O código imprime "1899.90".
# b) O código imprime "SMARTPHONE".
# c) Erro (AttributeError): O objeto agora é um número e números não têm letras maiúsculas.
# d) O código imprime "None".
# e) O Python converte o número para string automaticamente.






















# Exemplo 2: Login de Usuário (Vazio para Texto)
# usuario = None
# print(f"Usuário logado: {usuario} ({type(usuario)})")
# usuario = "admin_unifel"
# print(f"Usuário logado: {usuario} ({type(usuario)})")


# QUIZ 2: Qual a utilidade do None nesse contexto?
# a) Reservar um espaço na Stack sem criar nada no Heap.
# b) Inicializar a variável com um tipo neutro para evitar erros de "variável não definida".
# c) Converter qualquer entrada para 'nulo'.
# d) Apagar permanentemente o disco rígido.
# e) É apenas um comentário que o Python ignora.






# Exemplo 3: Contador de Tentativas (Número para Status)

# tentativas = 3
# print(f"Tentativas restantes: {tentativas} ({type(tentativas)})")
# tentativas = "BLOQUEADO"
# print(f"Tentativas restantes: {tentativas} ({type(tentativas)})")

# 🧠 QUIZ 3: No momento que tentativas passa a ser "BLOQUEADO", o que acontece com o número 3 ?
# a) Ele é somado ao texto.
# b) Ele vira uma constante protegida.
# c) Fica órfão e será removido pelo Garbage Collector.
# d) Ele permanece na Stack esperando ser usado.
# e) O Python o transforma em False.











# Exemplo 4: Controle de Drone
# altitude = 10
# print(f"Altitude: {altitude} ({type(altitude)})")
# altitude = 10.5
# print(f"Altitude: {altitude} ({type(altitude)})")

# 🧠 QUIZ 4: Por que o Python permite essa troca sem erros?
# a) Porque Inteiro e Float são exatamente o mesmo tipo.
# b) Porque o Python é estaticamente tipado.
# c) Devido à tipagem dinâmica, que permite que a referência aponte para qualquer novo objeto.
# d) Porque o sinal de ponto . é ignorado pelo interpretador.
# e) Somente se usarmos o comando cast.














# Exemplo 5: Conversor de String para Cálculo

# preco_web = "250.00"
# print(preco_web * 1.1) # MORREU!❌ A iteração de repetição precisa ser INTEIRO
# preco_final = float(preco_web) 
# print(f"Preço final: {preco_final * 1.1} ({type(preco_final)})")


# 🧠 QUIZ 5: O que aconteceria se tentássemos fazer "250.00" * 2 ?
# a) O resultado seria 500.00.
# b) O resultado seria "250.00250.00" (Sobrecarga de operador repete a string).
# c) Ocorrerá um TypeError imediato.
# d) O resultado seria 250.00.
# e) O Python arredondaria para 250.












# _________________


# QUIZ: O Mestre da Sobrecarga e Precisão
# Pergunta 1: Por que print(0.6 + 0.3 == 0.9) resulta em False no Python?

# a) Devido à imprecisão do float binário
# (o resultado real é 0.8999_mais_alguma_coisa).

# b) Porque o Python errou a conta.

# c) Porque você esqueceu de usar parênteses.

# d) Porque 0.9 é um número inteiro para o Python.











# Pergunta 2: O que acontece se eu rodar print("Cuidado" * 0)?
# a) Imprime "Cuidado".
# b) Dá um erro de valor.
# c) Imprime uma string vazia.
# d) Imprime o número 0.













# Pergunta 3: Qual o resultado de print("5" == 5)?
# a) True, porque o valor é o mesmo.
# b) False, Python é fortemente tipado (String nunca é igual a um Int).
# c) TypeError.
# d) 55.



# nome = "jorge"
# print("jorge" == nome) # TRUE









# Pergunta 4: Por que print("abc" * 2.5) gera um erro?
# a) Porque Strings só podem ser multiplicadas por Floats.
# b) Porque o Python não aceita números decimais em prints.
# c) Porque o resultado seria muito grande para a memória.
# d) Porque a sobrecarga de * p/ Strings exige multiplicador Int (discreto).














# Pergunta 5: Analise o código: x = [1, 2] e y = x + [3]. Qual o valor de y?
# a) [1, 2, 3] (O + em listas = junção/concatenação).
# b) [1, 2, [3]] pois o [3] foi agregado a uma lista já existente.
# c) TypeError: essa operação não pode existir em listas.
# d) [6], pois 3 * 2 = 6, e 6 * 1 = 6 mesmo.
