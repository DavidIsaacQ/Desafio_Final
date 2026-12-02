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

