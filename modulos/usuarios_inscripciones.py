"""
usuarios_inscripciones.py - Gestión de usuarios, asignación docente e inscripciones.

Permite registrar estudiantes, docentes y padres con sus credenciales,
asignar docentes a las secciones creadas en admin_config.py ('Materia | Sección')
e inscribir estudiantes evitando duplicados. No usa variables globales:
todos los datos se reciben por parámetro (listas) y se modifican ahí mismo.
"""

ROL_ESTUDIANTE = "ESTUDIANTE"
ROL_DOCENTE = "DOCENTE"
ROL_PADRE = "PADRE"
MAX_MATERIAS_ESTUDIANTE = 6
MIN_LONGITUD_CLAVE = 6
CREDITOS_POR_MATERIA = 4.0


# ---------------------------------------------------------------------------
# Funciones auxiliares (compatibles con admin_config.py / validaciones.py)
# ---------------------------------------------------------------------------

def leer_texto(mensaje):
    """Pide un texto no vacío.
    Recibe: mensaje (str) que se muestra al usuario.
    Retorna: el texto sin espacios sobrantes (str)."""
    while True:
        texto = input(mensaje).strip()
        if texto != "":
            return texto
        print("  Error: el campo no puede estar vacío.")


def leer_entero(mensaje, minimo, maximo):
    """Pide un número entero dentro de un rango, sin cerrarse con errores.
    Recibe: mensaje (str), minimo (int) y maximo (int), ambos inclusive.
    Retorna: el entero validado (int)."""
    while True:
        dato = input(mensaje).strip()
        if not dato.isdigit():
            print("  Error: escriba un número entero.")
            continue
        numero = int(dato)
        if numero < minimo or numero > maximo:
            print(f"  Error: el valor debe estar entre {minimo} y {maximo}.")
        else:
            return numero


def buscar_elemento(lista, valor):
    """Busca un texto en una lista sin distinguir mayúsculas/minúsculas.
    Recibe: lista (list de str) y valor (str) a buscar.
    Retorna: la posición del elemento o -1 si no existe (int)."""
    posicion = -1
    for i in range(len(lista)):
        if lista[i].upper() == valor.upper():
            posicion = i
            break
    return posicion


def elegir_de_lista(titulo, opciones):
    """Muestra una lista numerada y pide que el usuario elija una opción.
    Recibe: titulo (str) y opciones (list de str, con al menos 1 elemento).
    Retorna: la posición elegida en la lista (int, empieza en 0)."""
    print(titulo)
    for i in range(len(opciones)):
        print(f"  {i + 1}. {opciones[i]}")
    elegida = leer_entero("Seleccione una opción: ", 1, len(opciones))
    return elegida - 1


# ---------------------------------------------------------------------------
# Validaciones y búsquedas de usuarios
# ---------------------------------------------------------------------------

def validar_clave(clave):
    """Valida longitud mínima, ausencia de espacios y al menos un dígito
    recorriendo la cadena carácter por carácter.
    Recibe: clave (str).
    Retorna: True si es válida, False en caso contrario (bool)."""
    if len(clave) < MIN_LONGITUD_CLAVE:
        return False

    contador_digitos = 0
    tiene_espacios = False  # bandera

    for caracter in clave:
        if caracter == " ":
            tiene_espacios = True
            break
        if caracter.isdigit():
            contador_digitos += 1

    return (not tiene_espacios) and (contador_digitos >= 1)


def buscar_usuario_por_id(usuarios, id_buscado):
    """Busca un usuario por su ID institucional.
    Recibe: usuarios (list de list) e id_buscado (str).
    Retorna: la posición en la lista o -1 si no existe (int)."""
    posicion = -1
    for i in range(len(usuarios)):
        if usuarios[i][0].upper() == id_buscado.upper():
            posicion = i
            break
    return posicion


def filtrar_usuarios_por_rol(usuarios, rol_objetivo):
    """Filtra los usuarios registrados según su rol.
    Recibe: usuarios (list de list) y rol_objetivo (str).
    Retorna: sublista con los usuarios que coinciden con el rol (list)."""
    filtrados = []
    for usuario in usuarios:
        if usuario[2] == rol_objetivo:
            filtrados.append(usuario)
    return filtrados


# ---------------------------------------------------------------------------
# Funciones asignadas: Registro, Asignación e Inscripción
# ---------------------------------------------------------------------------

def registrar_usuario(usuarios):
    """Registra estudiantes, docentes o padres con sus credenciales evitando
    IDs o nombres de usuario duplicados.
    Recibe: usuarios (list de list con formato [id, nombre, rol, user, clave]).
    Retorna: True si se registró correctamente, False si hubo error (bool)."""
    print("\n--- REGISTRO DE USUARIO ---")
    id_usuario = leer_texto("ID institucional (ej. EST-01, DOC-01, PAD-01): ").upper()

    if buscar_usuario_por_id(usuarios, id_usuario) != -1:
        print("  Error: ese ID institucional ya está registrado.")
        return False

    nombre_crudo = leer_texto("Nombre y apellido: ")
    partes_nombre = nombre_crudo.split()
    if len(partes_nombre) < 2:
        print("  Error: ingrese al menos un nombre y un apellido.")
        return False
    nombre_completo = " ".join(partes_nombre).title()

    roles_disponibles = [ROL_ESTUDIANTE, ROL_DOCENTE, ROL_PADRE]
    pos_rol = elegir_de_lista("Seleccione el rol del usuario:", roles_disponibles)
    rol_elegido = roles_disponibles[pos_rol]

    credencial_user = leer_texto("Nombre de usuario (sin espacios, mín. 4 caracteres): ")
    if len(credencial_user) < 4 or " " in credencial_user:
        print("  Error: el nombre de usuario debe tener al menos 4 caracteres y sin espacios.")
        return False

    user_duplicado = False  # bandera
    for u in usuarios:
        if u[3].upper() == credencial_user.upper():
            user_duplicado = True
            break

    if user_duplicado:
        print("  Error: ese nombre de usuario ya está en uso.")
        return False

    clave = leer_texto(
        f"Contraseña (mín. {MIN_LONGITUD_CLAVE} caracteres y al menos 1 número): "
    )
    if not validar_clave(clave):
        print("  Error: la contraseña no cumple los requisitos de seguridad.")
        return False

    usuarios.append([id_usuario, nombre_completo, rol_elegido, credencial_user, clave])
    print(f"  Usuario '{nombre_completo}' ({rol_elegido}) registrado correctamente.")
    return True


def asignar_profesor_materia(usuarios, secciones, asignaciones):
    """Asigna un docente registrado a una sección ('Materia | Sección'),
    evitando asignar más de un docente a la misma sección.
    Recibe: usuarios (list), secciones (list de str) y asignaciones (list de list
    con formato [id_docente, nombre_docente, seccion]).
    Retorna: True si se realizó la asignación, False en caso contrario (bool)."""
    print("\n--- ASIGNACIÓN DE DOCENTE A MATERIA/SECCIÓN ---")

    if len(secciones) == 0:
        print("  No hay secciones disponibles. Deben crearse en Configuración Inicial.")
        return False

    docentes = filtrar_usuarios_por_rol(usuarios, ROL_DOCENTE)
    if len(docentes) == 0:
        print("  No hay docentes registrados. Registre un docente primero.")
        return False

    opciones_docentes = []
    for doc in docentes:
        opciones_docentes.append(f"{doc[0]} - {doc[1]}")
    pos_doc = elegir_de_lista("Docentes disponibles:", opciones_docentes)
    docente_elegido = docentes[pos_doc]

    pos_sec = elegir_de_lista("Secciones disponibles:", secciones)
    seccion_elegida = secciones[pos_sec]

    ya_asignada = False  # bandera
    for asig in asignaciones:
        if asig[2].upper() == seccion_elegida.upper():
            ya_asignada = True
            break

    if ya_asignada:
        print(f"  Error: '{seccion_elegida}' ya tiene un docente asignado.")
        return False

    asignaciones.append([docente_elegido[0], docente_elegido[1], seccion_elegida])
    print(f"  Asignación exitosa: Prof. {docente_elegido[1]} -> {seccion_elegida}.")
    return True


def inscribir_estudiante(usuarios, asignaciones, inscripciones):
    """Inscribe a un estudiante en una sección con docente asignado,
    evitando inscripciones duplicadas en la misma materia.
    Recibe: usuarios (list), asignaciones (list) e inscripciones (list de list
    con formato [id_estudiante, nombre_estudiante, seccion, creditos]).
    Retorna: los créditos inscritos (float) o 0.0 si no se completó."""
    print("\n--- INSCRIPCIÓN DE ESTUDIANTE ---")

    if len(asignaciones) == 0:
        print("  No hay secciones con docente asignado disponibles para inscripción.")
        return 0.0

    estudiantes = filtrar_usuarios_por_rol(usuarios, ROL_ESTUDIANTE)
    if len(estudiantes) == 0:
        print("  No hay estudiantes registrados. Registre un estudiante primero.")
        return 0.0

    opciones_est = []
    for est in estudiantes:
        opciones_est.append(f"{est[0]} - {est[1]}")
    pos_est = elegir_de_lista("Estudiantes disponibles:", opciones_est)
    estudiante_elegido = estudiantes[pos_est]
    id_est = estudiante_elegido[0]

    materias_actuales = 0  # contador
    for ins in inscripciones:
        if ins[0] == id_est:
            materias_actuales += 1

    if materias_actuales >= MAX_MATERIAS_ESTUDIANTE:
        print(f"  Error: el estudiante alcanzó el máximo de {MAX_MATERIAS_ESTUDIANTE} materias.")
        return 0.0

    opciones_oferta = []
    for asig in asignaciones:
        opciones_oferta.append(f"{asig[2]} (Prof. {asig[1]})")
    pos_oferta = elegir_de_lista("Oferta académica (Secciones con docente):", opciones_oferta)
    seccion_elegida = asignaciones[pos_oferta][2]

    materia_nueva = seccion_elegida.split("|")[0].strip().upper()

    duplicado = False  # bandera
    for ins in inscripciones:
        if ins[0] == id_est:
            materia_inscrita = ins[2].split("|")[0].strip().upper()
            if materia_inscrita == materia_nueva:
                duplicado = True
                break

    if duplicado:
        print(f"  Error: el estudiante ya está inscrito en la materia '{materia_nueva.title()}'.")
        return 0.0

    inscripciones.append([id_est, estudiante_elegido[1], seccion_elegida, CREDITOS_POR_MATERIA])
    print(f"  Inscripción completada: {estudiante_elegido[1]} -> {seccion_elegida}.")
    return CREDITOS_POR_MATERIA


def retirar_inscripcion(inscripciones):
    """Elimina una inscripción existente de un estudiante.
    Recibe: inscripciones (list de list).
    Retorna: los créditos liberados (float) o 0.0 si no se retiró nada."""
    print("\n--- RETIRAR INSCRIPCIÓN DE ESTUDIANTE ---")
    if len(inscripciones) == 0:
        print("  No hay inscripciones registradas.")
        return 0.0

    opciones = []
    for ins in inscripciones:
        opciones.append(f"{ins[1]} ({ins[0]}) -> {ins[2]}")
    pos = elegir_de_lista("Seleccione la inscripción a retirar:", opciones)

    eliminada = inscripciones.pop(pos)
    print(f"  Retiro exitoso: {eliminada[1]} de {eliminada[2]}.")
    return eliminada[3]


def listar_registros_academicos(usuarios, asignaciones, inscripciones, total_creditos):
    """Muestra en consola los usuarios, asignaciones docentes e inscripciones.
    Recibe: usuarios (list), asignaciones (list), inscripciones (list) y
    total_creditos (float).
    Retorna: nada (solo imprime)."""
    print("\n" + "=" * 44)
    print("   REGISTROS DE USUARIOS E INSCRIPCIONES")
    print("=" * 44)

    print(f"\nUsuarios registrados ({len(usuarios)})")
    if len(usuarios) == 0:
        print("  (sin registros)")
    for i in range(len(usuarios)):
        u = usuarios[i]
        print(f"  {i + 1}. [{u[2]}] {u[0]} - {u[1]} (user: {u[3]})")

    print(f"\nAsignaciones docentes ({len(asignaciones)})")
    if len(asignaciones) == 0:
        print("  (sin registros)")
    for i in range(len(asignaciones)):
        a = asignaciones[i]
        print(f"  {i + 1}. {a[2]} -> Prof. {a[1]} ({a[0]})")

    print(f"\nInscripciones activas ({len(inscripciones)})")
    if len(inscripciones) == 0:
        print("  (sin registros)")
    for i in range(len(inscripciones)):
        ins = inscripciones[i]
        print(f"  {i + 1}. {ins[1]} ({ins[0]}) -> {ins[2]} [{ins[3]:.1f} créd.]")

    print(f"\nTotal acumulado de créditos inscritos: {total_creditos:.1f}")
    print("=" * 44)


# ---------------------------------------------------------------------------
# Submenú del módulo y función main()
# ---------------------------------------------------------------------------

def menu_usuarios_inscripciones(usuarios, secciones, asignaciones, inscripciones, total_creditos):
    """Submenú de gestión de usuarios e inscripciones.
    Recibe: las listas compartidas del sistema y total_creditos (float).
    Retorna: total_creditos actualizado (float)."""
    seguir = True  # bandera

    while seguir:
        print("\n--- GESTIÓN DE USUARIOS E INSCRIPCIONES ---")
        print("1. Registrar usuario (Estudiante / Docente / Padre)")
        print("2. Asignar profesor a materia/sección")
        print("3. Inscribir estudiante en sección")
        print("4. Retirar inscripción de estudiante")
        print("5. Ver usuarios, asignaciones e inscripciones")
        print("6. Salir / Volver")
        opcion = leer_entero("Seleccione una opción: ", 1, 6)

        if opcion == 1:
            registrar_usuario(usuarios)
        elif opcion == 2:
            asignar_profesor_materia(usuarios, secciones, asignaciones)
        elif opcion == 3:
            creditos = inscribir_estudiante(usuarios, asignaciones, inscripciones)
            if creditos > 0.0:
                total_creditos += creditos
        elif opcion == 4:
            creditos_retirados = retirar_inscripcion(inscripciones)
            if creditos_retirados > 0.0:
                total_creditos -= creditos_retirados
        elif opcion == 5:
            listar_registros_academicos(usuarios, asignaciones, inscripciones, total_creditos)
        else:
            seguir = False

    return total_creditos


def main():
    """Controlador del menú de pruebas independiente del módulo."""
    usuarios = []
    secciones = []
    asignaciones = []
    inscripciones = []
    total_creditos = 0.0  # acumulador

    menu_usuarios_inscripciones(
        usuarios, secciones, asignaciones, inscripciones, total_creditos
    )


if __name__ == "__main__":
    main()
