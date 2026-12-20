
# Programa de gestión de mascotas
# Programación tradicional

# Variables globales
nombre = ""
especie = ""
edad = 0

# Función para registrar una mascota
def registrar_mascota():
    global nombre, especie, edad

    print("=== REGISTRO DE MASCOTA ===")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = int(input("Ingrese la edad de la mascota: "))

# Función para mostrar la información
def mostrar_informacion():
    print("\n=== INFORMACIÓN DE LA MASCOTA ===")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad, "años")

# Función principal
def main():
    registrar_mascota()
    mostrar_informacion()

# Ejecutar el programa
main()
