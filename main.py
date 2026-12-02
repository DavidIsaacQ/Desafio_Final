from operaciones import (
    registrar_expediente,
    buscar_expediente_por_dni,
    listar_expedientes,
)
from persistencia import cargar_expedientes, guardar_expedientes

OPCION_REGISTRAR = "1"
OPCION_BUSCAR = "2"
OPCION_LISTAR = "3"
OPCION_SALIR = "4"

codigos = []
dnis = []
nombres = []
apellidos = []
correos = []
telefonos = []
asuntos = []
descripciones = []


def mostrar_menu():
    print("\n=============================================")
    print("   MESA DE PARTES DIGITAL - MDSJL (CONSOLA)  ")
    print("=============================================")
    print("1. Registrar nuevo expediente")
    print("2. Buscar expediente por DNI")
    print("3. Listar todos los expedientes")
    print("4. Salir")
    print("=============================================")


def ejecutar_sistema():
    cargar_expedientes(codigos, dnis, nombres, apellidos, correos, telefonos, asuntos, descripciones)

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == OPCION_REGISTRAR:
            registrar_expediente(codigos, dnis, nombres, apellidos, correos, telefonos, asuntos, descripciones)
            guardar_expedientes(codigos, dnis, nombres, apellidos, correos, telefonos, asuntos, descripciones)
        elif opcion == OPCION_BUSCAR:
            buscar_expediente_por_dni(codigos, dnis, nombres, apellidos, correos, telefonos, asuntos, descripciones)
        elif opcion == OPCION_LISTAR:
            listar_expedientes(codigos, dnis, nombres, apellidos, correos, telefonos, asuntos, descripciones)
        elif opcion == OPCION_SALIR:
            print("Cerrando el sistema. ¡Hasta luego!")
            break
        else:
            print("[!] Opción inválida. Intente nuevamente.")


if __name__ == "__main__":
    ejecutar_sistema()