import os
from datetime import datetime

ARCHIVO_EXPEDIENTES = "expedientes.txt"
ESTADOS_VALIDOS = ("REGISTRADO", "EN REVISION", "OBSERVADO", "ATENDIDO")


# ==========================================
# 1. FUNCIONES DE VALIDACIÓN Y CADENAS
# ==========================================

def limpiar_texto(texto):
    """Normaliza cadenas: elimina espacios extremos, colapsa múltiples y pasa a mayúsculas."""
    partes = texto.strip().upper().split()
    return " ".join(partes)


def validar_dni(dni):
    """Valida que el DNI tenga exactamente 8 dígitos numéricos."""
    dni_limpio = dni.strip()
    return len(dni_limpio) == 8 and dni_limpio.isdigit()


def validar_codigo(codigo):
    """Valida el formato EXP-XXXX (ej. EXP-0001)."""
    cod = codigo.strip().upper()
    if len(cod) != 8:
        return False
    if cod[:4] != "EXP-" or cod[4] == "-":
        return False
    return cod[4:].isdigit()


def formatear_expediente(codigo, dni, ciudadano, asunto, estado, fecha):
    """Construye una línea estructurada para persistencia en archivo de texto."""
    return f"{codigo}|{dni}|{ciudadano}|{asunto}|{estado}|{fecha}"


def mostrar_encabezado(titulo):
    """Función sin retorno para imprimir encabezados de consola."""
    linea = "=" * 60
    print(f"\n{linea}\n{titulo.center(60)}\n{linea}")


# ==========================================
# 2. PERSISTENCIA DE DATOS (ARCHIVOS)
# ==========================================

def cargar_expedientes(codigos, dnis, ciudadanos, asuntos, estados, fechas):
    """Lee el archivo de expedientes y puebla los arreglos paralelos."""
    codigos.clear()
    dnis.clear()
    ciudadanos.clear()
    asuntos.clear()
    estados.clear()
    fechas.clear()

    if not os.path.exists(ARCHIVO_EXPEDIENTES):
        with open(ARCHIVO_EXPEDIENTES, "w", encoding="utf-8") as archivo:
            pass
        return 0

    with open(ARCHIVO_EXPEDIENTES, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            registro = linea.strip()
            if not registro:
                continue
            campos = registro.split("|")
            if len(campos) == 6:
                codigos.append(campos[0])
                dnis.append(campos[1])
                ciudadanos.append(campos[2])
                asuntos.append(campos[3])
                estados.append(campos[4])
                fechas.append(campos[5])

    return len(codigos)


def guardar_expedientes(codigos, dnis, ciudadanos, asuntos, estados, fechas):
    """Guarda todos los arreglos paralelos en el archivo de texto."""
    total = len(codigos)
    with open(ARCHIVO_EXPEDIENTES, "w", encoding="utf-8") as archivo:
        for i in range(total):
            linea = formatear_expediente(
                codigos[i],
                dnis[i],
                ciudadanos[i],
                asuntos[i],
                estados[i],
                fechas[i]
            )
            archivo.write(linea + "\n")
    return total


# ==========================================
# 3. OPERACIONES SOBRE ARREGLOS PARALELOS
# ==========================================

def buscar_indice_por_codigo(codigos, codigo_buscado):
    """Retorna el índice del expediente si existe, o -1 si no se encuentra."""
    objetivo = codigo_buscado.strip().upper()
    for i in range(len(codigos)):
        if codigos[i] == objetivo:
            return i
    return -1


def generar_siguiente_codigo(codigos):
    """Genera el siguiente código correlativo con formato EXP-0001."""
    max_numero = 0
    for cod in codigos:
        if validar_codigo(cod):
            numero = int(cod[4:])
            if numero > max_numero:
                max_numero = numero
    return f"EXP-{max_numero + 1:04d}"


def registrar_expediente(codigos, dnis, ciudadanos, asuntos, estados, fechas):
    """Solicita datos, valida entradas, agrega a los arreglos y guarda en disco."""
    mostrar_encabezado("REGISTRO DE NUEVO EXPEDIENTE")

    codigo_sugerido = generar_siguiente_codigo(codigos)
    print(f"Código sugerido por el sistema: {codigo_sugerido}")
    entrada_cod = input("Ingrese código (Enter para usar el sugerido): ").strip()

    if entrada_cod == "":
        codigo = codigo_sugerido
    else:
        codigo = entrada_cod.upper()
        if not validar_codigo(codigo):
            print("Error: El código debe tener el formato EXP-0001.")
            return False
        if buscar_indice_por_codigo(codigos, codigo) != -1:
            print("Error: Ya existe un expediente con ese código.")
            return False

    dni = input("DNI del ciudadano (8 dígitos): ").strip()
    if not validar_dni(dni):
        print("Error: El DNI debe contener exactamente 8 dígitos numéricos.")
        return False

    ciudadano = limpiar_texto(input("Nombres y apellidos del ciudadano: "))
    if len(ciudadano) < 3:
        print("Error: Debe ingresar un nombre de ciudadano válido.")
        return False

    asunto = limpiar_texto(input("Asunto del trámite: "))
    if len(asunto) < 5:
        print("Error: El asunto debe tener al menos 5 caracteres.")
        return False

    fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M")
    estado_inicial = ESTADOS_VALIDOS[0]

    codigos.append(codigo)
    dnis.append(dni)
    ciudadanos.append(ciudadano)
    asuntos.append(asunto)
    estados.append(estado_inicial)
    fechas.append(fecha_actual)

    guardar_expedientes(codigos, dnis, ciudadanos, asuntos, estados, fechas)
    print(f"\nExpediente {codigo} registrado y guardado correctamente.")
    return True


def consultar_expediente(codigos, dnis, ciudadanos, asuntos, estados, fechas):
    """Busca y muestra un expediente por código o por DNI."""
    mostrar_encabezado("CONSULTA DE EXPEDIENTE")
    criterio = input("Ingrese Código (EXP-0001) o DNI (8 dígitos): ").strip().upper()

    if not criterio:
        print("Error: Debe ingresar un criterio de búsqueda.")
        return

    encontrados = 0
    for i in range(len(codigos)):
        if codigos[i] == criterio or dnis[i] == criterio:
            encontrados += 1
            print(f"\n--- Resultado #{encontrados} ---")
            print(f"Código    : {codigos[i]}")
            print(f"DNI       : {dnis[i]}")
            print(f"Ciudadano : {ciudadanos[i]}")
            print(f"Asunto    : {asuntos[i]}")
            print(f"Estado    : {estados[i]}")
            print(f"Fecha/Hora: {fechas[i]}")

    if encontrados == 0:
        print("No se encontraron expedientes que coincidan con la búsqueda.")


def actualizar_estado_expediente(codigos, dnis, ciudadanos, asuntos, estados, fechas):
    """Permite cambiar el estado de un expediente existente y persiste el cambio."""
    mostrar_encabezado("ACTUALIZAR ESTADO DE EXPEDIENTE")
    codigo = input("Ingrese el código del expediente (ej. EXP-0001): ").strip().upper()
    indice = buscar_indice_por_codigo(codigos, codigo)

    if indice == -1:
        print("No se encontró el expediente indicado.")
        return

    print(f"Expediente: {codigos[indice]} | Ciudadano: {ciudadanos[indice]} | Estado actual: {estados[indice]}")
    print("Estados disponibles:")
    for idx, est in enumerate(ESTADOS_VALIDOS, start=1):
        print(f"  {idx}. {est}")

    opcion = input("Seleccione el número del nuevo estado: ").strip()
    if not opcion.isdigit():
        print("Error: Debe ingresar un número válido.")
        return

    num_opcion = int(opcion)
    if num_opcion < 1 or num_opcion > len(ESTADOS_VALIDOS):
        print("Error: Opción fuera de rango.")
        return

    estados[indice] = ESTADOS_VALIDOS[num_opcion - 1]
    guardar_expedientes(codigos, dnis, ciudadanos, asuntos, estados, fechas)
    print(f"Estado actualizado a '{estados[indice]}' y guardado en archivo.")


def ordenar_expedientes_burbuja(codigos, dnis, ciudadanos, asuntos, estados, fechas, criterio="codigo"):
    """Ordena los arreglos paralelos mediante intercambio (burbuja) por código o ciudadano."""
    n = len(codigos)
    if n < 2:
        return

    for i in range(n - 1):
        intercambio = False
        for j in range(n - 1 - i):
            if criterio == "ciudadano":
                condicion = ciudadanos[j] > ciudadanos[j + 1]
            else:
                condicion = codigos[j] > codigos[j + 1]

            if condicion:
                codigos[j], codigos[j + 1] = codigos[j + 1], codigos[j]
                dnis[j], dnis[j + 1] = dnis[j + 1], dnis[j]
                ciudadanos[j], ciudadanos[j + 1] = ciudadanos[j + 1], ciudadanos[j]
                asuntos[j], asuntos[j + 1] = asuntos[j + 1], asuntos[j]
                estados[j], estados[j + 1] = estados[j + 1], estados[j]
                fechas[j], fechas[j + 1] = fechas[j + 1], fechas[j]
                intercambio = True
        if not intercambio:
            break


def listar_expedientes(codigos, dnis, ciudadanos, asuntos, estados, fechas):
    """Muestra el listado completo de expedientes registrados."""
    mostrar_encabezado("LISTADO GENERAL DE EXPEDIENTES")
    total = len(codigos)

    if total == 0:
        print("No hay expedientes registrados actualmente.")
        return

    for i in range(total):
        print(
            f"[{i + 1:02d}] {codigos[i]} | DNI: {dnis[i]} | "
            f"{ciudadanos[i]} | {asuntos[i]} | {estados[i]} | {fechas[i]}"
        )
    print(f"\nTotal de expedientes: {total}")


def menu_ordenamiento(codigos, dnis, ciudadanos, asuntos, estados, fechas):
    """Submenú para ordenar expedientes y guardar el orden en el archivo."""
    mostrar_encabezado("ORDENAR EXPEDIENTES")
    print("1. Ordenar por Código de expediente (ascendente)")
    print("2. Ordenar por Nombre del ciudadano (A - Z)")
    opcion = input("Seleccione una opción: ").strip()

    if opcion == "1":
        ordenar_expedientes_burbuja(codigos, dnis, ciudadanos, asuntos, estados, fechas, "codigo")
        guardar_expedientes(codigos, dnis, ciudadanos, asuntos, estados, fechas)
        print("Expedientes ordenados por código y guardados.")
    elif opcion == "2":
        ordenar_expedientes_burbuja(codigos, dnis, ciudadanos, asuntos, estados, fechas, "ciudadano")
        guardar_expedientes(codigos, dnis, ciudadanos, asuntos, estados, fechas)
        print("Expedientes ordenados por ciudadano y guardados.")
    else:
        print("Opción no válida.")


# ==========================================
# 4. MENÚ PRINCIPAL Y EJECUCIÓN
# ==========================================

def mostrar_menu():
    """Muestra las opciones principales del prototipo."""
    mostrar_encabezado("MESA DE PARTES DIGITAL - PROTOTIPO")
    print("1. Registrar expediente")
    print("2. Consultar expediente (por código o DNI)")
    print("3. Listar todos los expedientes")
    print("4. Ordenar expedientes")
    print("5. Actualizar estado de expediente")
    print("6. Salir")


def main():
    """Función principal que inicializa los arreglos y controla el flujo."""
    codigos = []
    dnis = []
    ciudadanos = []
    asuntos = []
    estados = []
    fechas = []

    cantidad_cargada = cargar_expedientes(
        codigos, dnis, ciudadanos, asuntos, estados, fechas
    )
    print(f"Sistema iniciado. Registros cargados desde '{ARCHIVO_EXPEDIENTES}': {cantidad_cargada}")

    while True:
        mostrar_menu()
        opcion = input("Ingrese una opción (1-6): ").strip()

        if opcion == "1":
            registrar_expediente(codigos, dnis, ciudadanos, asuntos, estados, fechas)
        elif opcion == "2":
            consultar_expediente(codigos, dnis, ciudadanos, asuntos, estados, fechas)
        elif opcion == "3":
            listar_expedientes(codigos, dnis, ciudadanos, asuntos, estados, fechas)
        elif opcion == "4":
            menu_ordenamiento(codigos, dnis, ciudadanos, asuntos, estados, fechas)
        elif opcion == "5":
            actualizar_estado_expediente(codigos, dnis, ciudadanos, asuntos, estados, fechas)
        elif opcion == "6":
            guardar_expedientes(codigos, dnis, ciudadanos, asuntos, estados, fechas)
            print("Datos guardados. Cerrando el sistema de mesa de partes...")
            break
        else:
            print("Opción inválida. Por favor, elija entre 1 y 6.")


if __name__ == "__main__":
    main()