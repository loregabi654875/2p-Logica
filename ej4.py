# Solicitar datos al usuario
salario = float(input("Ingresa el salario base en Bs: "))
antiguedad = int(input("Ingresa los años de antigüedad: "))

# Calcular el bono según las condiciones
if antiguedad > 10 or salario < 2500:
    bono = salario * 0.20
elif antiguedad >= 5 and antiguedad <= 10 and salario >= 2500 and salario <= 5000:
    bono = salario * 0.10
else:
    bono = salario * 0.05

# Calcular salario total
total_pagar = salario + bono

# Mostrar resultados
print("Monto del bono:", bono, "Bs")
print("Salario total a pagar:", total_pagar, "Bs")