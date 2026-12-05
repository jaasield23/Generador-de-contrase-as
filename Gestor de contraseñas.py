
# ==========================================
# PROYECTO: GENERADOR SEGURO DE CONTRASEÑAS
# Lenguaje: Python
# ==========================================

import random

print("===================================")
print(" GENERADOR SEGURO DE CONTRASEÑAS")
print("===================================")

while True:

    print("\nBienvenido al generador de contraseñas")
    print("Configure las opciones para crear su contraseña segura.")

    # Seleccionar la longitud

    longitud = int(input("\nIngrese la longitud de la contraseña: "))

    # Seleccionar los tipos de caracteres

    print("\nSeleccione los tipos de caracteres:")

    mayusculas = input("¿Incluir mayúsculas? (s/n): ").lower()
    minusculas = input("¿Incluir minúsculas? (s/n): ").lower()
    numeros = input("¿Incluir números? (s/n): ").lower()
    simbolos = input("¿Incluir símbolos? (s/n): ").lower()

    # Validar la configuración

    if longitud <= 0:
        print("Error: La longitud debe ser mayor que cero.")

    elif mayusculas != "s" and minusculas != "s" and numeros != "s" and simbolos != "s":
        print("Error: Debe seleccionar al menos un tipo de carácter.")

    else:
        print("Configuración válida.")

        # Preparar los caracteres

        caracteres = ""

        if mayusculas == "s":
            caracteres = caracteres + "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

        if minusculas == "s":
            caracteres = caracteres + "abcdefghijklmnopqrstuvwxyz"

        if numeros == "s":
            caracteres = caracteres + "0123456789"

        if simbolos == "s":
            caracteres = caracteres + "!@#$%&*"

        # Generar contraseña

        contrasena = ""

        for i in range(longitud):
            contrasena = contrasena + random.choice(caracteres)

        print("\nContraseña generada:", contrasena)

    # Preguntar si desea generar otra contraseña

    otra = input("\n¿Desea generar otra contraseña? (s/n): ").lower()

    if otra != "s":
        print("Gracias por utilizar el generador.")
        break

        
