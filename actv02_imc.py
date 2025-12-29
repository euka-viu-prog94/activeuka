# Variables para el calculo del IMC
peso = 70 # en kilogramos
altura = 1.75 # altura en m

# Calculo del IMC
#imc = peso / (altura * altura )
imc = peso / (altura ** 2)
print (imc)

# Clasificar el resultado
if imc < 18.5:
   print("Déficit de peso")
elif 18.5 and imc < 24.9:
 print("Peso normal")

