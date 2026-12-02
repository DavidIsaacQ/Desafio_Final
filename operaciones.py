from validaciones import (
    solicitar_dni,
    solicitar_nombre_valido,
    solicitar_correo,
    solicitar_telefono,
    solicitar_texto_obligatorio,
)


def generar_codigo_expediente(codigos):
    siguiente_numero = len(codigos) + 1
    return f"EXP-{siguiente_numero:03d}"


def registrar_expediente(codigos, dnis, nombres, apellidos, correos, telefonos, asuntos, descripciones):
    print("\n--- REGISTRO DE NUEVO EXPEDIENTE ---")
    codigo = generar_codigo_expediente(codigos)
    dni = solicitar_dni()
    nombre = solicitar_nombre_valido("Nombres: ")
    apellido = solicitar_nombre_valido("Apellidos: ")
    correo = solicitar_correo()
    telefono = solicitar_telefono()
    asunto = solicitar_texto_obligatorio("Asunto del trámite: ")
    descripcion = solicitar_texto_obligatorio("Descripción detallada: ")

    codigos.append(codigo)
    dnis.append(dni)
    nombres.append(nombre)
    apellidos.append(apellido)
    correos.append(correo)
    telefonos.append(telefono)
    asuntos.append(asunto)
    descripciones.append(descripcion)

    print(f"\n[OK] Expediente registrado con éxito. Código asignado: {codigo}")


def buscar_expediente_por_dni(codigos, dnis, nombres, apellidos, correos, telefonos, asuntos, descripciones):
    print("\n--- BÚSQUEDA DE EXPEDIENTE POR DNI ---")
    if len(codigos) == 0:
        print("[i] Aún no hay expedientes registrados en el sistema.")
        return

    dni_buscado = input("Ingrese el DNI a consultar: ").strip()
    encontrado = False

    for i in range(len(dnis)):
        if dnis[i] == dni_buscado:
            print("-" * 45)
            print(f"Código      : {codigos[i]}")
            print(f"Ciudadano   : {nombres[i]} {apellidos[i]} (DNI: {dnis[i]})")
            print(f"Contacto    : {correos[i]} | Tel: {telefonos[i]}")
            print(f"Asunto      : {asuntos[i]}")
            print(f"Descripción : {descripciones[i]}")
            encontrado = True

    if not encontrado:
        print(f"[i] No se encontraron expedientes registrados con el DNI {dni_buscado}.")


def ordenar_expedientes_burbuja(codigos, dnis, nombres, apellidos, correos, telefonos, asuntos, descripciones):
    total = len(codigos)
    for i in range(total - 1):
        for j in range(total - 1 - i):
            if codigos[j] > codigos[j + 1]:
                codigos[j], codigos[j + 1] = codigos[j + 1], codigos[j]
                dnis[j], dnis[j + 1] = dnis[j + 1], dnis[j]
                nombres[j], nombres[j + 1] = nombres[j + 1], nombres[j]
                apellidos[j], apellidos[j + 1] = apellidos[j + 1], apellidos[j]
                correos[j], correos[j + 1] = correos[j + 1], correos[j]
                telefonos[j], telefonos[j + 1] = telefonos[j + 1], telefonos[j]
                asuntos[j], asuntos[j + 1] = asuntos[j + 1], asuntos[j]
                descripciones[j], descripciones[j + 1] = descripciones[j + 1], descripciones[j]


def listar_expedientes(codigos, dnis, nombres, apellidos, correos, telefonos, asuntos, descripciones):
    print("\n--- LISTADO GENERAL DE EXPEDIENTES ---")
    if len(codigos) == 0:
        print("[i] Aún no hay expedientes registrados en el sistema.")
        return

    ordenar_expedientes_burbuja(codigos, dnis, nombres, apellidos, correos, telefonos, asuntos, descripciones)

    for i in range(len(codigos)):
        print("-" * 45)
        print(f"Código      : {codigos[i]}")
        print(f"Ciudadano   : {nombres[i]} {apellidos[i]} (DNI: {dnis[i]})")
        print(f"Contacto    : {correos[i]} | Tel: {telefonos[i]}")
        print(f"Asunto      : {asuntos[i]}")
        print(f"Descripción : {descripciones[i]}")