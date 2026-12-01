
def listar_expedientes(codigos, dnis, nombres, apellidos, correos,
                       telefonos, asuntos, descripciones):
    print("\n--- LISTADO GENERAL DE EXPEDIENTES ---")
    if len(codigos) == 0:
        print("[i] Aún no hay expedientes registrados en el sistema.")
        return

    ordenar_expedientes_burbuja(codigos, dnis, nombres, apellidos,
                                correos, telefonos, asuntos, descripciones)

    for i in range(len(codigos)):
        print("=" * 45)
        print(f"[{codigos[i]}] - {asuntos[i]}")
        print(f"  Solicitante : {nombres[i]} {apellidos[i]} (DNI: {dnis[i]})")
        print(f"  Contacto    : {correos[i]} | Tel: {telefonos[i]}")
        print(f"  Detalle     : {descripciones[i]}")
    print("=" * 45)


ARCHIVO_DATOS = "expedientes.txt"


def guardar_expedientes(codigos, dnis, nombres, apellidos, correos, telefonos, asuntos, descripciones):
    with open(ARCHIVO_DATOS, "w", encoding="utf-8") as archivo:
        for i in range(len(codigos)):
            linea = f"{codigos[i]}|{dnis[i]}|{nombres[i]}|{apellidos[i]}|{correos[i]}|{telefonos[i]}|{asuntos[i]}|{descripciones[i]}\n"
            archivo.write(linea)


def cargar_expedientes(codigos, dnis, nombres, apellidos, correos, telefonos, asuntos, descripciones):
    try:
        with open(ARCHIVO_DATOS, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                datos = linea.strip().split("|")
                if len(datos) == 8:
                    codigos.append(datos[0])
                    dnis.append(datos[1])
                    nombres.append(datos[2])
                    apellidos.append(datos[3])
                    correos.append(datos[4])
                    telefonos.append(datos[5])
                    asuntos.append(datos[6])
                    descripciones.append(datos[7])
    except FileNotFoundError:
        pass
    
if __name__ == "__main__":
    c, d, n, a, cor, tel, asu, des = ["EXP-001"], ["12345678"], ["Luis"], ["Vega"], ["l@mail.com"], ["999888777"], ["Consulta"], ["Prueba"]
    guardar_expedientes(c, d, n, a, cor, tel, asu, des)
    print("Archivo guardado correctamente.")
