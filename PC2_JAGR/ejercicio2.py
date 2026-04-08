# Jeferson Alessandro Gomez Reyes
# Division de una herencia (Banrural)

# Una persona recibio una herencia de Q10,000. Quiere repartirla de la siguiente manera:
# 40% para invertir en un negocio
# 25% para ahorrar en el banco
# El resto sera para gastos personales

#Monto total
herencia = 10000

# Calculos
inversion = herencia * 0.40
ahorro = herencia * 0.25
gastos = herencia - (inversion + ahorro)

print(" ")
print(">>> Banrural <<<")
print("Inversion >" , inversion)
print("Ahorro >", ahorro)
print("Gastos personales >" , gastos)