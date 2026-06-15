# OPERADOR IS (compara o ENDEREÇO de memória)
a = [1,2]
b = [1,2]

print(a == b) # True!!
print()
print(a is b) # True
print()

print("\n" + "=" * 30)


# O Python pega a função bool() e pergunta se True é True (você não precisa perguntar)
# idade == True
idade = 10
if (idade):
    print( f"\n Foi verdadeiro!! Idade é {idade} ")


print("\n" + "=" * 30 + "\n")


# FUNÇÃO BOOL()
print(bool(0)) # False
print(bool(1)) # True
print(bool("")) # False
print(bool(0.0)) # False
print(bool("Olá")) # True
print(bool([])) # False


print("\n" + "=" * 30 + "\n\n")

# PRÁTICA
idade = int(input( " Digite a idade: "))

if idade < 18:
    print( " Você é de menor! \n")
elif 18 <= idade <= 20:
        print( " Você é de maior (acabou de sair da adolescência)! \n")
elif 30 <= idade <= 45:
    print( " Você é um adulto maduro! \n")
elif 46 <= idade <= 64:
    print( " Você está na terceira idade! \n")
else:
    print( " Já anda de graça no Buzu (coroaaa)! \n")



print("\n" + "=" * 30 + "\n\n")


# O "sentimento" do Python
# Vc não precisa "== True"

nome = input(" Qual o seu nome?? ")

# Programação ruim:
# if nome != "":
#      print(f"\n Bem-vindo ao mundo Python, {nome}")


# if profissional:
if nome:
     print(f"\n Bem-vindo ao mundo Python, {nome}")
else:
     print("\n ERRO: O campo não pode estar vazio. Tente novamente!! \n\n")


print("\n" + "=" * 30 + "\n\n")







# IF TERNÁRIO
# if de uma condição só pode ser um if ternário

# TROQUE ISSO (if comum)
if idade >= 18:
     status = " Pode entrar na festa 18+ \n"
else:
     status = " Você não pode entrar, de menor!! \n"

# POR ISSO (if ternário):
status = " Pode entrar na festa 18+ \n" if idade >= 18 else " Você não pode entrar, de menor!! \n"





# A ORDEM NO ELIF IMPORTA!

# ERRADO:
if idade >= 18: print( "Adulto! ")
elif idade >= 65: print ("Idoso! ")
     

# CERTO é:
if idade >= 65: print ("Idoso! ")
elif idade >= 18: print( "Adulto! ")
else: print( " De manor! ")