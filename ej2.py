# pedir la edad al usuario
edad = int(input("Ingresa tu edad: "))

# Verificar si la edad es válida
if edad < 0:
    print("Edad no válida")
elif edad >= 18:
    print("Acceso concedido al sistema")
else:
    print("Acceso denegado: Eres menor de edad")
