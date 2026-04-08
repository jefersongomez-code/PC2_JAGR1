# Jeferson Alessandro Gomez Reyes
# Un trabajador gana Q500 diarios y trabaja 22 dias al mes.
# 10% por seguro
# 5% por fondo de ahorro

#Datos
salario_diario = 500
dias_trabajado = 22

# calculo del salario bruto
salario_bruto = salario_diario * dias_trabajado

# Descuento
descuento_seguro = salario_bruto * 0.10
descuento_ahorro = salario_bruto * 0.05

# Salario neto
salario_neto = salario_bruto - (descuento_seguro + descuento_ahorro)

print(" ")
print("Descuento por seguro >" , descuento_seguro)
print("Descuento por ahorro >" , descuento_ahorro)
print("Salario neto >" , salario_neto)