# Palabra clave secreta
clave_secreta = "Python2026"

# Solicitar la palabra al usuario
palabra = input("Ingresa la palabra clave: ")

# Bucle de validación
while palabra != clave_secreta:
    print("Palabra incorrecta. Intenta nuevamente.")
    palabra = input("Ingresa la palabra clave: ")

# Mensaje cuando la clave es correcta
print("Identidad verificada. Iniciando sesión...")