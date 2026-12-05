

# ==========================================
# PROYECTO: GESTOR DE CONTRASEÑAS
# Lenguaje: Python
# ==========================================

print("===================================")
print("     GESTOR DE CONTRASEÑAS")
print("===================================")

print("Bienvenido al generador de contraseñas")
print("Configure las opciones para crear su contraseña segura.")

# Seleccionar la longitud de la contraseña

longitud = int(input("\nIngrese la longitud de la contraseña: "))

# Seleccionar los tipos de caracteres

print("\nSeleccione los tipos de caracteres que desea incluir:")

mayusculas = input("¿Incluir letras mayúsculas? (s/n): ").lower()
minusculas = input("¿Incluir letras minúsculas? (s/n): ").lower()
numeros = input("¿Incluir números? (s/n): ").lower()
simbolos = input("¿Incluir caracteres especiales? (s/n): ").lower()

# Validar la configuración

if longitud <= 0:
    print("Error: La longitud debe ser mayor que cero.")

elif mayusculas != "s" and minusculas != "s" and numeros != "s" and simbolos != "s":
    print("Error: Debe seleccionar al menos un tipo de carácter.")

else:
    print("Configuración válida.")
    