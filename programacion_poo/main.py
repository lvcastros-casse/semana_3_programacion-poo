
# Programa principal
# Gestión de mascotas utilizando POO

# Importar la clase Mascota
from mascota import Mascota

def main():

    print("=== REGISTRO DE DOS MASCOTAS ===")

    # Registrar la primera mascota
    print("\nPrimera mascota")
    nombre1 = input("Ingrese el nombre: ")
    especie1 = input("Ingrese la especie: ")
    edad1 = int(input("Ingrese la edad: "))

    # Crear el primer objeto
    mascota1 = Mascota(nombre1, especie1, edad1)

    # Registrar la segunda mascota
    print("\nSegunda mascota")
    nombre2 = input("Ingrese el nombre: ")
    especie2 = input("Ingrese la especie: ")
    edad2 = int(input("Ingrese la edad: "))

    # Crear el segundo objeto
    mascota2 = Mascota(nombre2, especie2, edad2)

    # Mostrar información y sonidos
    print("\n===== PRIMERA MASCOTA =====")
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    print("\n===== SEGUNDA MASCOTA =====")
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()

# Ejecutar el programa
if __name__ == "__main__":
    main()