def solicitar_dni():
    while True:
        dni = input("Ingrese DNI (8 dígitos): ").strip()
        if len(dni) == 8 and dni.isdigit():
            return dni
        print("[!] Error: El DNI debe tener exactamente 8 dígitos numéricos.")


def solicitar_telefono():
    while True:
        tel = input("Ingrese Teléfono (9 dígitos): ").strip()
        if len(tel) == 9 and tel.isdigit():
            return tel
        print("[!] Error: El teléfono debe tener exactamente 9 dígitos numéricos.")


def solicitar_correo():
    while True:
        correo = input("Ingrese Correo electrónico: ").strip().lower()
        partes = correo.split("@")
        if len(partes) == 2 and len(partes[0]) > 0 and "." in partes[1] and " " not in correo:
            return correo
        print("[!] Error: Formato de correo inválido (ej. usuario@dominio.com).")


def solicitar_nombre_valido(mensaje):
    while True:
        texto = input(mensaje).strip()
        if len(texto) >= 2 and texto.replace(" ", "").isalpha():
            return texto.title()
        print("[!] Error: Ingrese solo letras (mínimo 2 caracteres).")


def solicitar_texto_obligatorio(mensaje):
    while True:
        texto = input(mensaje).strip()
        if len(texto) >= 3:
            return texto
        print("[!] Error: Este campo es obligatorio (mínimo 3 caracteres).")