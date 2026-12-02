import os

ARCHIVO_DATOS = "expedientes.txt"


def guardar_expedientes(codigos, dnis, nombres, apellidos, correos, telefonos, asuntos, descripciones):
    with open(ARCHIVO_DATOS, "w", encoding="utf-8") as archivo:
        for i in range(len(codigos)):
            linea = (
                f"{codigos[i]}|{dnis[i]}|{nombres[i]}|{apellidos[i]}|"
                f"{correos[i]}|{telefonos[i]}|{asuntos[i]}|{descripciones[i]}\n"
            )
            archivo.write(linea)


def cargar_expedientes(codigos, dnis, nombres, apellidos, correos, telefonos, asuntos, descripciones):
    if not os.path.exists(ARCHIVO_DATOS):
        return

    with open(ARCHIVO_DATOS, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            linea_limpia = linea.strip()
            if linea_limpia == "":
                continue
            campos = linea_limpia.split("|")
            if len(campos) == 8:
                codigos.append(campos[0])
                dnis.append(campos[1])
                nombres.append(campos[2])
                apellidos.append(campos[3])
                correos.append(campos[4])
                telefonos.append(campos[5])
                asuntos.append(campos[6])
                descripciones.append(campos[7])