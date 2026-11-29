import getpass

import datos

MAX_INTENTOS = 3


# ---------------------------------------------------------------------------
# Entrada de datos con validación
# ---------------------------------------------------------------------------
def pedir_texto(mensaje, obligatorio=True, actual=None):
    """Si 'actual' tiene valor (modo edición), Enter conserva el valor actual."""
    sufijo = f" [{actual}]" if actual else ""
    while True:
        valor = input(f"{mensaje}{sufijo}: ").strip()
        if not valor and actual is not None:
            return actual
        if valor or not obligatorio:
            return valor
        print("Este campo es obligatorio.")


def pedir_edad(actual=None):
    sufijo = f" [{actual}]" if actual is not None else ""
    while True:
        valor = input(f"Edad{sufijo}: ").strip()
        if not valor and actual is not None:
            return actual
        if valor.isdecimal() and 5 <= int(valor) <= 99:
            return int(valor)
        print("Edad no válida (debe ser un número entre 5 y 99).")


def pedir_correo(actual=None):
    while True:
        valor = pedir_texto("Correo (opcional)", obligatorio=False, actual=actual)
        if valor == "" or ("@" in valor and "." in valor.split("@")[-1]):
            return valor
        print("Correo no válido (ejemplo: nombre@correo.com).")


def pedir_telefono(actual=None):
    while True:
        valor = pedir_texto("Teléfono (opcional)", obligatorio=False, actual=actual)
        limpio = valor.replace("-", "").replace(" ", "").replace("+", "")
        if valor == "" or limpio.isdecimal():
            return valor
        print("Teléfono no válido (solo números, espacios o guiones).")


# ---------------------------------------------------------------------------
# Login
# ---------------------------------------------------------------------------
def iniciar_sesion():
    print("\n=== INICIO DE SESIÓN ===")
    for intento in range(1, MAX_INTENTOS + 1):
        usuario = input("Usuario: ").strip().lower()
        password = getpass.getpass("Contraseña: ")

        registro = datos.DATOS["usuarios"].get(usuario)
        if registro and datos.verificar_password(
            password, registro["password"], registro["sal"]
        ):
            if registro["rol"] not in datos.ROLES_VALIDOS:
                print("Rol no válido. Contacta al administrador.")
                return None
            print(f"\nBienvenido, {usuario} (rol: {registro['rol']})")
            return {"usuario": usuario, "rol": registro["rol"]}

        print(f"Usuario o contraseña incorrectos. Intentos restantes: {MAX_INTENTOS - intento}")

    print("Demasiados intentos fallidos.")
    return None


# ---------------------------------------------------------------------------
# Opciones del sistema
# ---------------------------------------------------------------------------
def gestionar_usuarios(_sesion):
    print("\n=== CREAR USUARIO ===")
    nombre = input("Nuevo usuario: ").strip().lower()
    password = getpass.getpass("Contraseña: ")
    print("Roles válidos:", ", ".join(datos.ROLES_VALIDOS))
    rol = input("Rol: ").strip().lower()

    if datos.crear_usuario(nombre, password, rol):
        print(f"Usuario '{nombre}' creado con rol '{rol}'.")
    else:
        print("No se pudo crear: el usuario ya existe, el nombre o la contraseña "
              "están vacíos, o el rol no es válido.")


def _mostrar_detalle(matricula, e):
    print(f"\nMatrícula: {matricula}")
    print(f"Nombre:    {e['nombre']} {e['apellido']}")
    print(f"Edad:      {e['edad']}")
    print(f"Carrera:   {e['carrera']}")
    print(f"Correo:    {e['correo'] or '-'}")
    print(f"Teléfono:  {e['telefono'] or '-'}")


def opcion_registrar(_sesion):
    print("\n=== REGISTRAR ESTUDIANTE ===")
    matricula = pedir_texto("Matrícula")
    if matricula in datos.DATOS["estudiantes"]:
        print("Ya existe un estudiante con esa matrícula.")
        return
    nombre = pedir_texto("Nombre")
    apellido = pedir_texto("Apellido")
    edad = pedir_edad()
    carrera = pedir_texto("Carrera")
    correo = pedir_correo()
    telefono = pedir_telefono()

    if datos.registrar_estudiante(matricula, nombre, apellido, edad, carrera, correo, telefono):
        print(f"Estudiante {nombre} {apellido} registrado correctamente.")
    else:
        print("No se pudo registrar al estudiante.")


def opcion_listar(_sesion):
    estudiantes = datos.DATOS["estudiantes"]
    if not estudiantes:
        print("\nNo hay estudiantes registrados.")
        return
    print(f"\n{'Matrícula':<12}{'Nombre':<28}{'Edad':<6}{'Carrera':<22}")
    print("-" * 68)
    for matricula, e in sorted(estudiantes.items()):
        nombre = f"{e['nombre']} {e['apellido']}"
        print(f"{matricula:<12}{nombre:<28}{e['edad']:<6}{e['carrera']:<22}")
    print(f"\nTotal: {len(estudiantes)}")


def opcion_buscar(_sesion):
    texto = pedir_texto("\nBuscar (matrícula, nombre, apellido o carrera)")
    resultados = datos.buscar_estudiantes(texto)
    if not resultados:
        print("No se encontraron estudiantes.")
        return
    for matricula, e in resultados:
        _mostrar_detalle(matricula, e)
    print(f"\nResultados: {len(resultados)}")


def opcion_editar(_sesion):
    print("\n=== EDITAR ESTUDIANTE ===")
    matricula = pedir_texto("Matrícula del estudiante")
    e = datos.DATOS["estudiantes"].get(matricula)
    if e is None:
        print("No existe un estudiante con esa matrícula.")
        return
    print("Pulsa Enter para mantener el valor actual.")
    nuevos = {
        "nombre": pedir_texto("Nombre", actual=e["nombre"]),
        "apellido": pedir_texto("Apellido", actual=e["apellido"]),
        "edad": pedir_edad(actual=e["edad"]),
        "carrera": pedir_texto("Carrera", actual=e["carrera"]),
        "correo": pedir_correo(actual=e["correo"]),
        "telefono": pedir_telefono(actual=e["telefono"]),
    }
    datos.editar_estudiante(matricula, nuevos)
    print("Estudiante actualizado.")


def opcion_eliminar(_sesion):
    print("\n=== ELIMINAR ESTUDIANTE ===")
    matricula = pedir_texto("Matrícula del estudiante")
    e = datos.DATOS["estudiantes"].get(matricula)
    if e is None:
        print("No existe un estudiante con esa matrícula.")
        return
    confirmar = input(f"¿Eliminar a {e['nombre']} {e['apellido']}? (s/n): ").strip().lower()
    if confirmar == "s":
        datos.eliminar_estudiante(matricula)
        print("Estudiante eliminado.")
    else:
        print("Operación cancelada.")


# ---------------------------------------------------------------------------
# Menús por rol
# ---------------------------------------------------------------------------
MENUS = {
    "admin": [
        ("Registrar estudiante", opcion_registrar),
        ("Listar estudiantes", opcion_listar),
        ("Buscar estudiante", opcion_buscar),
        ("Editar estudiante", opcion_editar),
        ("Eliminar estudiante", opcion_eliminar),
        ("Gestionar usuarios", gestionar_usuarios),
    ],
    "docente": [
        ("Registrar estudiante", opcion_registrar),
        ("Listar estudiantes", opcion_listar),
        ("Buscar estudiante", opcion_buscar),
        ("Editar estudiante", opcion_editar),
    ],
    "consulta": [
        ("Listar estudiantes", opcion_listar),
        ("Buscar estudiante", opcion_buscar),
    ],
}


def _mostrar_menu_rol(sesion):
    opciones = MENUS[sesion["rol"]]
    while True:
        print(f"\n=== MENÚ {sesion['rol'].upper()} ===")
        for i, (texto, _) in enumerate(opciones, start=1):
            print(f"{i}. {texto}")
        print("0. Cerrar sesión")

        eleccion = input("Elige una opción: ").strip()
        if eleccion == "0":
            datos.guardar_datos()
            print("Sesión cerrada.")
            return
        if eleccion.isdecimal() and 1 <= int(eleccion) <= len(opciones):
            accion = opciones[int(eleccion) - 1][1]
            accion(sesion)
            datos.guardar_datos()
        else:
            print("Opción no válida.")


def menu_principal():
    while True:
        print("\n=== SISTEMA DE REGISTRO DE ESTUDIANTES ===")
        print("1. Iniciar sesión")
        print("0. Salir")

        eleccion = input("Elige una opción: ").strip()
        if eleccion == "1":
            sesion = iniciar_sesion()
            if sesion:
                _mostrar_menu_rol(sesion)
        elif eleccion == "0":
            print("Hasta pronto.")
            break
        else:
            print("Opción no válida.")


def main():
    datos.cargar_datos()
    try:
        menu_principal()
    except (KeyboardInterrupt, EOFError):
        print("\nCerrando el sistema...")
    finally:
        datos.guardar_datos()


if __name__ == "__main__":
    main()
