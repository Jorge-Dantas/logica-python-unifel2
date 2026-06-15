mensagem = "Bem-vindo ao curso Python + Lógica Unifel 2026.5"

match mensagem:
    case "Bom dia":
        print(" Resposta automática: Bom dia, usuário! \n ")
    case _ if "palavrão" in mensagem:
        print(" Sua mensagem foi bloqueada por nosso sistema de detecção! \n")
    case _ if len(mensagem) > 100: # Lenght -> Tamanho!
        print(" Mensagem muito longa, escreva uma msg menor! \n")
    case _:
        print(" Mensagem enviada com sucesso!! \n")




# 1. A Ordem dos Fatores: Explique por que, em um sistema de faixas de desconto,
# começar a verificação por elif valor > 100: antes de if valor > 1000:
# pode ser considerado um "bug lógico".
# Nesse contexto, qual a regra de ouro para a ordem dos elif?

# valor = 10
# if valor <= 0:
#     print()
# elif valor > 100:
#     print()
# elif valor > 1000:
#     print()






# 2. Anatomia do ATM: No exercício do caixa eletrônico, utilizamos a
# combinação de // e % antes do match-case.
# Explique qual a função de cada um desses operadores na preparação dos
#  dados para que o match possa exibir as notas corretamente.









# 4. Aninhamento vs. Conjunção: Em termos de experiência do usuário (UX),
#  por que usar if idade >= 18: seguido de um if possui_ingresso:
#  interno é mais vantajoso do que usar uma única linha com
#  if idade >= 18 and possui_ingresso:?







# 5. Curto-Circuito Estratégico: Analise o código 
# if usuario_ativo and validar_token_no_servidor():. 
# 
# Como o Python utiliza o conceito de curto-circuito 
# para economizar recursos de rede (internet) nessa linha específica?








# 6. Boas Práticas Profissionais: Por que um desenvolvedor sênior
# prefere escrever if not ativo: em vez de if ativo == False:?
# Explique o conceito envolvido.

# LEGIBILIDADE!!
# PEP 8 (Boas práticas)







# 7. O Operador Ternário: Converta a estrutura abaixo para uma única
# linha de código (Operadores Lógicos), mantendo a mesma lógica:

# if saldo >= valor_saque:
#     status = "Autorizado"
# else:
#     status = "Saldo Insuficiente"

# status = saldo >= valor_saque and "Autorizado" or "Saldo Insuficiente"
# status = "Autorizado" if saldo >= valor_saque else "Saldo Insuficiente"






# 8. Analise o match-case abaixo e indique o resultado para:
# 
# v = 50
# match v:
#     case 10 | 20: print("A")
#     case 50: print("B")
#     case _ if v > 40: print("C")
#     case _: print("D")

# a) B e C
# b) D
# c) C
# d) B






# 9. Sobre o operador de pertencimento in, qual o resultado de
# 
# if "10" in [10, 20, 30]:?

# a) True
# b) False
# c) Error
# d) Converte "10" para int e retorna True.









# 10. Qual a saída do código abaixo considerando
# 
#  pontos = 0?

# status = "Iniciante"
# if pontos:
#     status = "Veterano"
# print(status)

# a) Iniciante
# b) Veterano
# c) True
# d) None









# 11. Qual a diferença entre == e is na avaliação de uma condição?
# a) == checa se os nomes são iguais; is checa se o valor é igual.
# b) == checa o conteúdo; is vê se os objetos tem o mesmo endereço.
# c) is é uma versão mais rápida do == usada apenas para números int e float.
# d) == é para if e is é exclusivo para match-case e strings.







# 12. No match-case, se quisermos que um case aceite
#  qualquer valor entre 100 e 200, como devemos escrever?
# a) case _ 100-200:
# b) case _ : range(100, 200)
# c) case _ if 100 <= valor <= 200:
# d) case _ if: valor > 100 and valor < 200








# 13. O que acontece se houver um erro de identação dentro de um elif?
# a) O Python ignora o erro e executa o else.
# b) O programa roda, mas o resultado será imprevisível.
# c) O Python interrompe a execução com um IndentationError.
# d) O if pai assume o controle da linha desalinhada.







# 14. Analise a expressão:
# print(True or print("Erro") and False).
# 
#  O que será exibido?

# a) Erro
# b) True
# c) False
# d) True e Erro








# 15. If ternário (moderno): Qual o resultado final da variável 
# 
# res após: 
# 
# res = "Acesso" if 10 > 5 else 0 or "Negado"?
# a) Acesso
# b) 0
# c) Negado
# d) True
