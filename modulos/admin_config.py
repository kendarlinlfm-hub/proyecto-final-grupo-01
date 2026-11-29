"""
admin_config.py - Configuración inicial (Paso 1) del administrador.

Permite crear años escolares, periodos, materias y secciones, y configurar
las reglas de evaluación (porcentajes que suman 100 %) y la nota mínima de
aprobación. No usa variables globales: todos los datos se reciben por
parámetro (listas) y se modifican ahí mismo.

Constantes que deben existir en modulos/constantes.py:

    NOTA_MAXIMA = 100
    NOTA_MINIMA_DEFECTO = 70
    TOTAL_PORCENTAJE = 100
    MAX_CRITERIOS = 6
    MAX_PERIODOS_POR_ANIO = 4
"""

from modulos.constantes import (
    NOTA_MAXIMA,
    NOTA_MINIMA_DEFECTO,
    TOTAL_PORCENTAJE,
    MAX_CRITERIOS,
    MAX_PERIODOS_POR_ANIO,
)


# ---------------------------------------------------------------------------
# Funciones auxiliares (si el grupo ya las tiene en validaciones.py,
# se pueden borrar de aquí y importarlas de allá)
# ---------------------------------------------------------------------------

# Autor: vianny rodriguez florian
def leer_texto(mensaje):
    """Pide un texto no vacío.
    Recibe: mensaje (str) que se muestra al usuario.
    Retorna: el texto sin espacios sobrantes (str)."""
    # Simulación de do-while: se ejecuta al menos una vez y se repite
    # mientras el dato sea inválido.
    while True:
        texto = input(mensaje).strip()
        if texto != "":
            return texto
        print("  Error: el campo no puede estar vacío.")


# Autor: vianny rodriguez florian
def leer_entero(mensaje, minimo, maximo):
    """Pide un número entero dentro de un rango, sin cerrarse con errores.
    Recibe: mensaje (str), minimo (int) y maximo (int), ambos inclusive.
    Retorna: el entero validado (int)."""
    # Simulación de do-while con while True y break/return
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


# Autor: vianny rodriguez florian
def buscar_elemento(lista, valor):
    """Busca un texto en una lista sin distinguir mayúsculas/minúsculas.
    Recibe: lista (list de str) y valor (str) a buscar.
    Retorna: la posición del elemento o -1 si no existe."""
    posicion = -1
    for i in range(len(lista)):
        if lista[i].upper() == valor.upper():
            posicion = i
            break  # interrumpe el ciclo al encontrarlo
    return posicion


# Autor: vianny rodriguez florian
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
# Años escolares
# ---------------------------------------------------------------------------

# Autor: vianny rodriguez florian
def crear_anio_escolar(anios):
    """Registra un año escolar con formato AAAA-AAAA (ej. 2026-2027).
    Recibe: anios (list de str) con los años ya creados; se modifica aquí.
    Retorna: True si se creó el año, False si no (formato inválido o repetido)."""
    anio = leer_texto("Año escolar (formato AAAA-AAAA, ej. 2026-2027): ")
    partes = anio.split("-")

    # Validación del formato recorriendo las partes del texto
    formato_valido = len(partes) == 2
    if formato_valido:
        for parte in partes:
            if len(parte) != 4 or not parte.isdigit():
                formato_valido = False
    if formato_valido and int(partes[1]) != int(partes[0]) + 1:
        formato_valido = False

    if not formato_valido:
        print("  Error: use el formato AAAA-AAAA con años consecutivos.")
        return False
    if buscar_elemento(anios, anio) != -1:
        print("  Error: ese año escolar ya existe.")
        return False

    anios.append(anio)
    print(f"  Año escolar {anio} creado correctamente.")
    return True


# ---------------------------------------------------------------------------
# Periodos y materias
# ---------------------------------------------------------------------------

# Autor: vianny rodriguez florian
def crear_periodo_y_materias(anios, periodos, materias):
    """Crea periodos para un año escolar y registra materias.
    Recibe: anios (list de str), periodos (list de str con formato
    'AAAA-AAAA | Periodo N') y materias (list de str). Las listas
    periodos y materias se modifican aquí.
    Retorna: la cantidad de elementos nuevos agregados (int)."""
    if len(anios) == 0:
        print("  Primero debe crear al menos un año escolar.")
        return 0

    agregados = 0  # contador de elementos nuevos

    # --- Periodos del año escogido ---
    pos_anio = elegir_de_lista("Años escolares disponibles:", anios)
    anio = anios[pos_anio]

    cantidad = leer_entero(
        f"¿Cuántos periodos desea crear para {anio}? (1-{MAX_PERIODOS_POR_ANIO}): ",
        1, MAX_PERIODOS_POR_ANIO)
    for numero in range(1, cantidad + 1):
        periodo = f"{anio} | Periodo {numero}"
        if buscar_elemento(periodos, periodo) == -1:
            periodos.append(periodo)
            agregados += 1
            print(f"  Creado: {periodo}")
        else:
            print(f"  Ya existía: {periodo}")

    # --- Materias ---
    print("\nRegistro de materias (escriba 0 para terminar).")
    seguir = True  # bandera que controla el ciclo
    while seguir:
        nombre = leer_texto("Nombre de la materia (0 para terminar): ")
        if nombre == "0":
            seguir = False
        elif buscar_elemento(materias, nombre) != -1:
            print("  Error: esa materia ya existe.")
        else:
            materias.append(nombre.title())
            agregados += 1
            print(f"  Materia '{nombre.title()}' registrada.")

    return agregados


# ---------------------------------------------------------------------------
# Secciones
# ---------------------------------------------------------------------------

# Autor: vianny rodriguez florian
def crear_secciones(materias, secciones):
    """Crea secciones (A, B, 1, 2...) para una materia existente.
    Recibe: materias (list de str) y secciones (list de str con formato
    'Materia | Sección'); secciones se modifica aquí.
    Retorna: la cantidad de secciones creadas (int)."""
    if len(materias) == 0:
        print("  Primero debe registrar al menos una materia.")
        return 0

    pos = elegir_de_lista("Materias disponibles:", materias)
    materia = materias[pos]
    creadas = 0  # contador

    while True:
        codigo = leer_texto("Código de sección (ej. A, B, 01; 0 para terminar): ").upper()
        if codigo == "0":
            break
        if not codigo.isalnum():
            print("  Error: use solo letras y números.")
            continue
        etiqueta = f"{materia} | {codigo}"
        if buscar_elemento(secciones, etiqueta) != -1:
            print("  Error: esa sección ya existe para la materia.")
        else:
            secciones.append(etiqueta)
            creadas += 1
            print(f"  Sección creada: {etiqueta}")

    return creadas


# ---------------------------------------------------------------------------
# Reglas de evaluación
# ---------------------------------------------------------------------------

# Autor: vianny rodriguez florian
def configurar_reglas_evaluacion(criterios, porcentajes):
    """Pide los criterios de evaluación (examen, tareas, etc.) con su porcentaje,
    validando que sumen exactamente 100, y luego la nota mínima de aprobación.
    Recibe: criterios (list de str) y porcentajes (list de int). Ambas se
    vacían y se rellenan con la nueva configuración.
    Retorna: la nota mínima de aprobación (int)."""
    print("\n=== Reglas de evaluación ===")
    print(f"Los porcentajes de todos los criterios deben sumar {TOTAL_PORCENTAJE}%.")

    # Simulación de do-while: se repite hasta que la suma sea exactamente 100
    while True:
        nuevos_criterios = []
        nuevos_porcentajes = []
        acumulado = 0  # acumulador de porcentajes

        cantidad = leer_entero(
            f"¿Cuántos criterios de evaluación? (1-{MAX_CRITERIOS}): ",
            1, MAX_CRITERIOS)

        for i in range(cantidad):
            nombre = leer_texto(f"  Criterio {i + 1} (ej. Examen, Tareas): ").title()
            while buscar_elemento(nuevos_criterios, nombre) != -1:
                print("  Error: ese criterio ya fue ingresado.")
                nombre = leer_texto(f"  Criterio {i + 1}: ").title()
            porcentaje = leer_entero(f"  Porcentaje de {nombre} (1-{TOTAL_PORCENTAJE}): ",
                                     1, TOTAL_PORCENTAJE)
            nuevos_criterios.append(nombre)
            nuevos_porcentajes.append(porcentaje)
            acumulado += porcentaje

        if acumulado == TOTAL_PORCENTAJE:
            break  # configuración válida
        print(f"  Error: los porcentajes suman {acumulado}%, deben sumar "
              f"{TOTAL_PORCENTAJE}%. Intente de nuevo.\n")

    # Se reemplaza el contenido de las listas recibidas (sin globales)
    criterios.clear()
    porcentajes.clear()
    for i in range(len(nuevos_criterios)):
        criterios.append(nuevos_criterios[i])
        porcentajes.append(nuevos_porcentajes[i])

    nota_minima = leer_entero(
        f"Nota mínima de aprobación (0-{NOTA_MAXIMA}, ej. {NOTA_MINIMA_DEFECTO}): ",
        0, NOTA_MAXIMA)
    print("  Reglas de evaluación guardadas.")
    return nota_minima


# ---------------------------------------------------------------------------
# Listado de la configuración
# ---------------------------------------------------------------------------

# Autor: vianny rodriguez florian
def listar_configuracion(anios, periodos, materias, secciones,
                         criterios, porcentajes, nota_minima):
    """Muestra en consola toda la configuración inicial registrada.
    Recibe: anios, periodos, materias, secciones, criterios (listas de str),
    porcentajes (list de int) y nota_minima (int).
    Retorna: nada (solo imprime)."""

    def imprimir_bloque(titulo, elementos):
        # Imprime un bloque numerado, o aviso si está vacío
        print(f"\n{titulo} ({len(elementos)})")
        if len(elementos) == 0:
            print("  (sin registros)")
        for i in range(len(elementos)):
            print(f"  {i + 1}. {elementos[i]}")

    print("\n" + "=" * 40)
    print("   CONFIGURACIÓN ACTUAL DEL SISTEMA")
    print("=" * 40)
    imprimir_bloque("Años escolares", anios)
    imprimir_bloque("Periodos", periodos)
    imprimir_bloque("Materias", materias)
    imprimir_bloque("Secciones", secciones)

    print("\nReglas de evaluación")
    if len(criterios) == 0:
        print("  (sin configurar)")
    else:
        total = 0  # acumulador
        for i in range(len(criterios)):
            print(f"  {criterios[i]:<15} {porcentajes[i]:>3}%")
            total += porcentajes[i]
        print(f"  {'TOTAL':<15} {total:>3}%")
        print(f"  Nota mínima de aprobación: {nota_minima}")
    print("=" * 40)


# ---------------------------------------------------------------------------
# Submenú del administrador
# ---------------------------------------------------------------------------

# Autor: vianny rodriguez florian
def menu_configuracion_inicial(anios, periodos, materias, secciones,
                               criterios, porcentajes, nota_minima):
    """Submenú de configuración inicial. Se repite hasta elegir volver.
    Recibe: las listas de configuración y nota_minima (int).
    Retorna: la nota mínima de aprobación actualizada (int)."""
    while True:
        print("\n--- CONFIGURACIÓN INICIAL (ADMINISTRADOR) ---")
        print("1. Crear año escolar")
        print("2. Crear periodos y materias")
        print("3. Crear secciones")
        print("4. Configurar reglas de evaluación")
        print("5. Ver configuración actual")
        print("6. Volver al menú principal")
        opcion = leer_entero("Seleccione una opción: ", 1, 6)

        if opcion == 1:
            crear_anio_escolar(anios)
        elif opcion == 2:
            crear_periodo_y_materias(anios, periodos, materias)
        elif opcion == 3:
            crear_secciones(materias, secciones)
        elif opcion == 4:
            nota_minima = configurar_reglas_evaluacion(criterios, porcentajes)
        elif opcion == 5:
            listar_configuracion(anios, periodos, materias, secciones,
                                 criterios, porcentajes, nota_minima)
        else:
            break  # volver al menú principal

    return nota_minima
