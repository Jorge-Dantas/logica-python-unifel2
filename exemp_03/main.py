import copy
# MUTÁVEIS
lista_a = ["a", "b", "c"]
lista_b = lista_a

lista_a.append("Abacate")

print(f"\n LISTA A: {lista_a} \n") # ALTEROU O OBJETO ORIGINAL
print(f" LISTA B: {lista_b} \n\n") # AGORA AS 2 VARIÁVEIS APONTAM PARA O MESMO OBJ HEAP!


print(f"ID Lista A: {id(lista_a)}        ||      ID Lista B: {id(lista_b)}")
print(f" São iguais?? {lista_a == lista_b}") # VALORES(HEAP) ["a", "b", "c", "Abacate"] é igual a ele mesmo? True!!


# SE EU QUISESSE COPIAR A LISTA SEM ALTERAR A ORIGINAL??
# Cópia rasa => Cria uma nova lista (RAM) com cópia dos itens da original, mas ID diferente!
lista_b = lista_a.copy()

print()
print("-" * 30)
print()

lista_b.append("Novo Item")

print(f"ID Lista A: {id(lista_a)}        ||      ID Lista B: {id(lista_b)}")
print(f" São iguais?? {lista_a == lista_b} \n")



print()
print("-" * 30)
print()


lista_d = [[1,2],[3,4]] # Lista de lista (matriz bidimensional)
# lista_e = lista_d.copy() # Cópia rasa
lista_e = copy.deepcopy(lista_d) # Cópia PROFUNDA (copia Tudo)


lista_e[0][0] = 111

print(f"\n\n LISTA E: {lista_e} \n")
print(f"\n\n LISTA D: {lista_d} \n")








# Pergunta 1: Eu tenho a = [1, 2] e b = a.
# Se eu fizer a = [1, 2, 3], o que acontece com b?

# a) b vira [1, 2, 3] pelo Efeito Espelho.
# b) O Python dá um erro de "Duplicate Reference".
# c) b continua sendo [1, 2].
# d) a e b passam a apontar para o mesmo endereço novo.








# Pergunta 2: Analise o código: x = "Python", y = "Python".
# O Python percebe que o conteúdo é igual e pode fazer
# ambos apontarem para o mesmo ID para economizar memória (Interning).
# Se eu fizer x = x + " 3", o que acontece com o ID de x?
# a) O ID permanece o mesmo, pois strings são otimizadas.
# b) O Python apaga o objeto "Python" original.
# c) O ID de y muda junto.
# d) O ID muda, pois strings são imutáveis e qualquer alteração gera
# um novo objeto.








# Pergunta 3: Qual a diferença fundamental
# entre lista_b = lista_a e lista_b = lista_a.copy() na memória?
# a) Nenhuma, o resultado final no print é igual.
# b) Na primeira, o ID muda; na segunda, o ID é o mesmo.
# c) Na primeira, temos duas etiquetas para um objeto.
# Na segunda, temos dois objetos diferentes com o mesmo conteúdo.
# d) O .copy() só funciona para números inteiros.








# Pergunta 4: Se as Tuplas são imutáveis, o que 
# acontece se eu tentar fazer minha_tupla.append(10)?
# a) O Python cria uma nova tupla com o 10.
# b) O Python converte a tupla em lista automaticamente.
# c) Erro (AttributeError): O objeto tupla sequer possui o método append.
# d) A tupla aceita o valor, mas não muda o seu ID.









# STACK x HEAP
# MUTÁVEL x IMUTÁVEL
# Pergunta 5: Por que entender o Garbage Collector
# é vital ao trabalhar com listas imensas?
# a) Para saber quando o Git vai apagar seu código.
# b) Para entender que, se você criar muitas referências (a=b, c=b, d=b),
# o objeto nunca será limpo da RAM, podendo causar lentidão.
# c) Porque o Garbage Collector converte globais em locais.
# d) Porque ele é o responsável por fazer o copy() das variáveis.






# Pergunta 6: Qual a saída deste código?
# a = [1, 2]
# b = a.copy()
# a.append(3)
# print(b)  
# a) [1, 2, 3] (Efeito espelho: b acompanha mudanças em a)
# b) [1, 2] (b é uma cópia independente feita antes da alteração)
# c) [1, 2, [3]] (o append cria uma sublista dentro de b)
# d) Erro (AttributeError: copy não funciona com listas simples)
