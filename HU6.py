def buscar_expediente_por_dni(codigos, dnis, nombres, apellidos, correos, telefonos, asuntos, descripciones):
    print("\n--- BÚSQUEDA DE EXPEDIENTE POR DNI ---")
    if len(codigos) == 0:
        print("[i] Aún no hay expedientes registrados en el sistema.")
        return

    dni_buscado = input("Ingrese el DNI a consultar: ").strip()
    encontrado = False

    for i in range(len(dnis)):
        if dnis[i] == dni_buscado:


