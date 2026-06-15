# Exemplo: sistema de acesso a um evento da UNIFEL

print("\n" + "=" * 30)

convidados = ["jorge", "helen", "ednei", "marlin", "emanuel", "cristovaldo", "edilson", "diego", "catarina", "anna", "muniz", "enzo"]

user = input(" Digite o nome para entrar: ").lower()

# Validação com "in"
if user in convidados:
    print( "\n Acesso autorizado: Bem-vindo ao evento Unifel Python v1.0! \n\n")

    idade = int(input(" Qual a sua idade? "))

    if idade >= 18:
        print(" Você recebeu uma pulseira para a área VIP. \n")
    else:
        print(" Você recebeu uma pulseira para a área KIDS! \n")
else:
    print("\n ACESSO NEGADO: Seu nome não está na lista, procure a recepção! \n")


print("\n" + "=" * 30 + "\n\n")

# Classificando a temperatura do ambiente do evento
temperatura = float(input(" Digite a temperatura: "))

if temperatura > 35: status = " Calor extremo no Salão! \n"
elif 25 <= temperatura <= 35: status = " Temperatura Suportável! \n"
elif 17 <= temperatura <= 25: status = " Temperatura Agradável! \n"
else: status = " Muito frio! \n"

print( f" O clima está: {status}")
    
print("\n" + "=" * 30 + "\n\n")

# Um menu de comandos da equipe do evento
opcao = input(" Escolha a opção: \n (A) Relatórios \n (B) Saldo \n (C) Sair \n").upper()

match opcao:
    case "A":
        print(" Gerando relatório detalhado do evento... \n")
    case "B":
        print(" Calculando saldo atual do evento... \n")
    case "C":
        print(" Saindo do sistema... Até logo! \n")
    case _:
        print(" Opção inválida, tente de novo! ")

print("\n" + "=" * 30 + "\n\n")








# Qual a função da identação no if?

# O que acontece se o if for False e não houver um else?

# Para que serve o operador in dentro de um if?

# Se eu tiver 3 elif e o primeiro for verdadeiro,
# o Python avalia os outros dois?

# Qual a diferença entre if usuario == "admin" e
# if "admin" in lista_usuarios?

# O que o símbolo _ (underscore) faz no match-case?

# Posso colocar um if dentro de outro if? Como se chama isso?

# Os elif / else é obrigatório em toda estrutura de decisão?

# Qual a diferença entre == e is?

# Se x = 10, qual o resultado de: if x > 5 and x < 15:?
