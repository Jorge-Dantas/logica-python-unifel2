# PYTHON
# while condicao:
#     codigo a rodar

# C, C#, C++, JAVA, JS
# while (condicao){
# codigo a executar; 
# }

# do{
# codigo a executar; 
# } while (condicao)

# Como imitar o do.. while no PYTHON:
# while True:
#     num = int(input(" Digite um número maior que 0: "))

#     if num > 10:
#         break # pare o loop!


# Quando usar
# ✅ listas
# ✅ strings
# ✅ dicionários
# ✅ arquivos
# ✅ banco de dados
# ✅ qualquer iterável


# Iterável real (mais comum)
nomes = ["Ana", "Emerson", "Helen", "Cristovaldo", "Emanuel"]

print("\n")
print(f"For em Iterável real (mais comum)")
for nome in nomes:
    print(f" Nome: {nome}")

print("\n")


# For em String
print(f"For em strings (muito comum)")
for letra in "Curso Lógica UNIFEL com Jorge Dantas (o melhor que nós temos) \n\n":
    print(letra, end="")


print("\n")

# Uso em dicionários (parece JSON)
# dict => PAR de CHAVE/VALOR (k,v) key,value
users = [
    {
        "nome": "Jorge","saldo": 5000.00,
    },
    {
        "nome": "Emanuel", "saldo": 9000.00
    }
]

for i, usuario in enumerate(users, start=1):
    print(f"--- Usuário #{i} ---")
    
    for chave, valor in usuario.items():
        print(f"{chave.capitalize()}: {valor}")
    print()

print("\n\n")



# For com else (incomum)
print("For com else (bastante incomum)")
for num in range(5):
    if num == 10:
        break
else:
    print(" Nunca encontrou! ")

print("\n\n")

usuarios = ["Emanuel", "Ana", "Catarina", "Sandra", "Jorge"]

for nome in usuarios:
    if nome == "Catarina":
        print(f"\n ACHOU! O nome é: {nome}\n")
        break
else:
    print("\n Catarina não existe no banco de dados!! \n")

# Segue daqui!

print("\n\n")

# For dentro de outro for (IA, matrizes, jogos, imagens, pixel, geolocalização, etc)
for linha in range(3):
    print()
    for coluna in range(3):
        print(linha, coluna)


print("\n\n")


# LIST COMPREHENSION (Fundalmentals Python)
pares = [ n for n in range(102) if n % 2 == 0 ]

print(f" Lista LIST COMPREHENSION: {pares} \n")

# A lista acima é tudo isso por debaixo do pano!!!
pares = [] # 2, 4, 6
for n in range(102):
    if n % 2 == 0:
        pares.append(n)

# + Elegante
# + Curto
# + Rápido
# + Idiomático (Jeito Pythonico!)



# range(início, fim_exclusivo, salto)
# O range NÃO CRIA uma lista de números em memória, ele cria um objeto LAZY IMUTÁVEL!
# Calcula sob demanda!
for mes in range(1, 13, 2):
    print(f"\n Relatório do mês {mes}...") # Pula de 2 em 2

# range(fim)
# range(inicio,fim)
# range(inicio,fim,pulo)

# RANGE NEGATIVO
# range(10,0,-2)
# 10, 8, 6, 4, 2


print("\n\n")

# ENUMERATE()
# Python tem 2 ÍNDICES:
# a. Índice técnico (sempre começa em 0)
# b. Índice de exibição (começa onde você quiser)

# enumerate(iterável,valor_inicial_indice)

# string[] lista = {"Python", "SQL", "Excel"};

# for (int i = 0; i < lista.Length; i++){
#     Console.WriteLine(" Lugar: {i + 1}: {lista[i]}");
# }

lista = ["Python", "SQL", "Excel"]

for i, item in enumerate(lista,start=1):
    print( f"Lugar: {i}: {item} \n")

    
print("\n\n")

# enumerate(lista,start=1)
# enumerate retorna uma TUPLA => [CONTADOR, ELEMENTO]!!
# enumerate CRIA AUTOMATICAMENTE um contador automático para qualquer iterável (STRING, LISTA, Etc)

# i = índice
# item = elemento (valor) da lista
# item na iteração 0: (1, "Python")
# item na iteração 1: (2, "SQL")
# item na iteração 2: (3, "Excel")

# Sem enumerate teríamos que fazer isso:
# for i in range(len(lista)):
#     print()

# Onde usar enumerate():
# Todos iteráveis, tais quais
# ✅ listas
# ✅ strings
# ✅ tuplas
# ✅ dicionários
# ✅ sets
# ✅ arquivos de texto
# ✅ bancos de dados


# Break, Continue, pass
for n in range(10):
    if n == 5: break # return do java, c#, c, c++, javascript
    if n % 2 == 0: continue
    print(n)

# Imprime números ímapres menores que 5!!

# Iteração automática!!
# O iterador do range dá o valor e o for atualiza a variável!

# ESCOPO NO FOR
# No Python: variáveis criadas no for continuam depois a existir!
# Em Python NÃO ESCOPO DE BLOCO para loops e condicionais (if, for, while)
# FUNÇÕES SIMM, TEM ESCOPO (variáveis morrem com a função)