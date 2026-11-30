Agrego reportes.py (Kendarlin Familia. Esta es mi version final,tomando en cuenta los codigos de mis companeros):

"""
reportes.py - Consultas y reportes en texto (Paso 5).

El estudiante o padre podra ver su tabla de notas, y generar
boletines (.txt), actas finales (.csv) y estadísticas de una sección.
No se usan variables globales aqui: todos los datos se reciben por parámetro (listas).

"""

ESTADO_APROBADO = "Aprobado"
ESTADO_COMPLETIVO = "Completivo"
ESTADO_REPROBADO = "Reprobado"


# ---------------------------------------------------------------------------
# Funciones auxiliares (compatibles con notas_calculo.py)
# ---------------------------------------------------------------------------

def leer_entero(mensaje, minimo, maximo):
    """Que hace: Pide un número entero dentro de un rango, sin cerrarse con errores.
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


def nombre_seguro(texto):
    """Que hace: Cambia los caracteres que Windows no deja usar en el nombre de un
    archivo (como | / : * ?) por guion bajo.
    Recibe: texto (str), por ejemplo 'Matemática | A'.
    Retorna: el texto listo para usar en un nombre de archivo (str)."""
    texto = texto.strip().replace(" | ", "_")
    resultado = ""
    for caracter in texto:
        if caracter.isalnum() or caracter == "-":
            resultado += caracter
        else:
            resultado += "_"
    return resultado


# ---------------------------------------------------------------------------
# Búsquedas y filtros
# ---------------------------------------------------------------------------

def obtener_calificaciones_estudiante(id_estudiante, calificaciones):
    """Que hace: Busca todas las calificaciones de un estudiante.
    Recibe: id_estudiante (str) y calificaciones (list de list).
    Retorna: sublista con las calificaciones de ese estudiante (list)."""
    propias = []
    for cal in calificaciones:
        if cal[0].upper() == id_estudiante.upper():
            propias.append(cal)
    return propias


def obtener_calificaciones_seccion(seccion, calificaciones):
    """Que hace: Busca todas las calificaciones de una sección.
    Recibe: seccion (str) y calificaciones (list de list).
    Retorna: sublista con las calificaciones de esa sección (list)."""
    de_seccion = []
    for cal in calificaciones:
        if cal[2].upper() == seccion.upper():
            de_seccion.append(cal)
    return de_seccion


def armar_lineas_notas(propias):
    """Que hace: Arma las líneas de la tabla de notas de un estudiante.
    Recibe: propias (list de list), las calificaciones de un solo estudiante.
    Retorna: lista de str con las líneas de la tabla."""
    lineas = []
    lineas.append(f"{'Sección':<24}{'Nota':>8}  Estado")
    lineas.append("-" * 46)

    suma = 0.0  # acumulador
    for cal in propias:
        lineas.append(f"{cal[2]:<24}{cal[4]:>8.2f}  {cal[5]}")
        suma += cal[4]

    lineas.append("-" * 46)
    lineas.append(f"{'Promedio':<24}{suma / len(propias):>8.2f}")
    return lineas


# ---------------------------------------------------------------------------
# Consulta en consola
# ---------------------------------------------------------------------------

def ver_notas_estudiante(id_estudiante, calificaciones):
    """Que hace: Muestra en consola la tabla de notas de un estudiante.
    Recibe: id_estudiante (str) y calificaciones (list de list).
    Retorna: True si tiene calificaciones, False si no (bool)."""
    propias = obtener_calificaciones_estudiante(id_estudiante, calificaciones)
    if len(propias) == 0:
        print("  No hay calificaciones registradas para ese estudiante.")
        return False

    print(f"\nNotas de {propias[0][1]} ({propias[0][0]})")
    for linea in armar_lineas_notas(propias):
        print(linea)
    return True


# ---------------------------------------------------------------------------
# Exportación a archivos
# ---------------------------------------------------------------------------

def generar_boletin_txt(id_estudiante, calificaciones, criterios):
    """Que hace: Guarda el boletín de un estudiante en un archivo .txt
    (boletin_ID.txt), con la tabla de notas y el detalle por evaluación.
    Recibe: id_estudiante (str), calificaciones (list de list) y
    criterios (list de list [nombre, porcentaje]).
    Retorna: el nombre del archivo creado (str), o "" si no se pudo."""
    propias = obtener_calificaciones_estudiante(id_estudiante, calificaciones)
    if len(propias) == 0:
        print("  No hay calificaciones registradas para ese estudiante.")
        return ""

    lineas = ["BOLETÍN DE NOTAS", "=" * 46,
              f"Matrícula:  {propias[0][0]}",
              f"Estudiante: {propias[0][1]}", ""]
    lineas = lineas + armar_lineas_notas(propias)

    lineas.append("")
    lineas.append("Detalle por evaluación")
    for cal in propias:
        lineas.append(f"  {cal[2]}")
        for i in range(len(criterios)):
            if i < len(cal[3]):
                lineas.append(f"    {criterios[i][0]} ({criterios[i][1]:g}%): {cal[3][i]:.1f}")

    archivo = f"boletin_{nombre_seguro(propias[0][0])}.txt"
    try:
        with open(archivo, "w", encoding="utf-8") as f:
            for linea in lineas:
                f.write(linea + "\n")
    except OSError:
        print("  Error: no se pudo guardar el archivo.")
        return ""

    print(f"  Boletín guardado: {archivo}")
    return archivo


def generar_acta_final_csv(seccion, calificaciones):
    """Que hace: Guarda el acta final de una sección en un archivo .csv
    (acta_SECCION.csv), con una fila por estudiante.
    Recibe: seccion (str) y calificaciones (list de list).
    Retorna: el nombre del archivo creado (str), o "" si no se pudo."""
    de_seccion = obtener_calificaciones_seccion(seccion, calificaciones)
    if len(de_seccion) == 0:
        print("  No hay calificaciones para esa sección.")
        return ""

    archivo = f"acta_{nombre_seguro(seccion)}.csv"
    try:
        # utf-8-sig para que Excel muestre bien las tildes
        with open(archivo, "w", encoding="utf-8-sig") as f:
            f.write("Matrícula,Nombre,Nota final,Estado\n")
            for cal in de_seccion:
                f.write(f"{cal[0]},{cal[1]},{cal[4]:.2f},{cal[5]}\n")
    except OSError:
        print("  Error: no se pudo guardar el archivo.")
        return ""

    print(f"  Acta final guardada: {archivo}")
    return archivo


# ---------------------------------------------------------------------------
# Estadísticas
# ---------------------------------------------------------------------------

def mostrar_estadisticas_curso(seccion, calificaciones):
    """Que hace: Muestra las estadísticas de una sección: promedio del curso,
    aprobados, completivos, reprobados, nota más alta y nota más baja.
    Recibe: seccion (str) y calificaciones (list de list).
    Retorna: True si hay calificaciones en la sección, False si no (bool)."""
    de_seccion = obtener_calificaciones_seccion(seccion, calificaciones)
    if len(de_seccion) == 0:
        print("  No hay calificaciones para esa sección.")
        return False

    suma = 0.0  # acumulador
    aprobados = 0  # contadores
    completivos = 0
    reprobados = 0
    mayor = de_seccion[0]
    menor = de_seccion[0]

    for cal in de_seccion:
        suma += cal[4]
        if cal[5] == ESTADO_APROBADO:
            aprobados += 1
        elif cal[5] == ESTADO_COMPLETIVO:
            completivos += 1
        else:
            reprobados += 1
        if cal[4] > mayor[4]:
            mayor = cal
        if cal[4] < menor[4]:
            menor = cal

    total = len(de_seccion)
    print(f"\nEstadísticas de {seccion}")
    print("-" * 46)
    print(f"Estudiantes:          {total}")
    print(f"Promedio del curso:   {suma / total:.2f}")
    print(f"Aprobados:            {aprobados} ({aprobados / total * 100:.1f}%)")
    print(f"Completivos:          {completivos}")
    print(f"Reprobados:           {reprobados}")
    print(f"Nota más alta:        {mayor[1]} ({mayor[4]:.2f})")
    print(f"Nota más baja:        {menor[1]} ({menor[4]:.2f})")
    return True


# ---------------------------------------------------------------------------
# Submenú del Estudiante / Padre
# ---------------------------------------------------------------------------

def menu_estudiante_padre(id_estudiante, calificaciones, criterios):
    """Que hace: Submenú del Estudiante/Padre. Se repite hasta elegir volver.
    Recibe: id_estudiante (str) del estudiante (o del hijo, si es padre),
    calificaciones (list de list) y criterios (list de list).
    Retorna: nada."""
    seguir = True  # bandera

    while seguir:
        print("\n--- CONSULTA DE NOTAS ---")
        print("1. Ver mis notas")
        print("2. Guardar boletín en .txt")
        print("3. Volver al menú principal")
        opcion = leer_entero("Seleccione una opción: ", 1, 3)

        if opcion == 1:
            ver_notas_estudiante(id_estudiante, calificaciones)
        elif opcion == 2:
            generar_boletin_txt(id_estudiante, calificaciones, criterios)
        else:
            seguir = False



