# Radar de Velocidade: Receba a velocidade de um carro.
# Se for até 80, exiba "Normal".
# Entre 81 e 100, "Multa Leve".
# Acima de 100, "Multa Grave - Apreensão".
    
    
print("\n" + "=" * 30 + "\n")

velocidade = float(input(" Digite a velocidade do veículo (km/h): "))

if velocidade > 100:
    status = " Multa Grave - Apreensão \n"
elif velocidade > 80:
    status = " Multa Leve \n"
# Problema: o user pode entrar com negativo e o else abaixo vai validar!
else:
    status = " Normal \n"

print(f" Resultado do radar: {status}")