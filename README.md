# proyecto-final-grupo-01
Proyecto 1: Sistema de control de calificaciones Un programa para que un profesor registre a los estudiantes de una sección, sus notas y obtenga las estadísticas del grupo.

integrante 3# Dariel Pichardo Tavera

El módulo usuarios_inscripciones.py gestiona el registro de personas y la carga académica del sistema modificando listas compartidas por parámetro, sin usar variables globales. A través de registrar_usuario() da de alta estudiantes, docentes y padres validando contraseñas y evitando IDs o nombres de usuario repetidos; con asignar_profesor_materia() vincula un único docente a cada sección creada en admin_config.py; y con inscribir_estudiante() matricula alumnos controlando el límite de seis materias y evitando duplicados en la misma asignatura. Todo el flujo se opera desde un menú interactivo protegido contra errores de entrada que además permite retirar inscripciones, llevar el acumulado de créditos y listar el resumen general en consola.

Integrante #5 (Kendarlin Familia):

Esta parte muestra las notas finales, genera boletines, muestra estadisticas, genera actas finales y las guarda en archivos.

Las Funciones son--

ver_notas_estudiante(): muestra en pantalla las notas de un estudiante y su promedio.
generar_boletin_txt(): guarda el boletín de un estudiante en un archivo .txt.
mostrar_estadisticas_curso(): muestra el promedio de una sección, los aprobados, completivos y reprobados, y las notas más alta y más baja.
generar_acta_final_csv(): guarda el acta de una sección en un archivo .csv.
menu_estudiante_padre(): menú para que el estudiante o el padre consulten sus notas.

Cómo funciona: Esta Usa la lista calificaciones que arma notas_calculo.py (Integrante 4), con el formato [id_estudiante, nombre, seccion, notas, nota_final, estado]. Las funciones no tienen datos escritos dentro, así que sirven para cualquier estudiante o sección.

Archivos que crea esta seccion del cdigo:--

boletin_ID.txt
acta_SECCION.csv

<img width="1886" height="1224" alt="image" src="https://github.com/user-attachments/assets/2fa0396d-c5cd-4334-a80b-03507b5a19f2" />
-------------------------------------------------------------------------------------------------------------------------------------
-------------------------------------------------------------------------------------------------------------------------------------


Welington Aracena

Sistema de Gestión Académica y Cálculo de Calificaciones

Asignatura:CSD-1930  
Sección:5604  

Participación Individual

| Rol | Nombre Completo | Matrícula | Usuario de GitHub |
-------------------------------------------------------------
| **Integrante 4** | **Welington Aracena** | [Tu Matrícula] | **[@welington-A](https://github.com)** |

-------------------------------------------------------------------------------------------------------------

## Descripción del Programa
Este sistema académico permite gestionar de forma integral el proceso de evaluación estudiantil desde la consola en Python. El programa administra la configuración inicial de materias y criterios porcentuales de evaluación, la inscripción de estudiantes y la asignación de profesores, e incorpora un submenú exclusivo para docentes con un motor automático de cálculo que valida las calificaciones ingresadas (de 0 a 100), calcula el promedio final ponderado y determina inmediatamente el estado académico de cada alumno (*Aprobado*, *Completivo* o *Reprobado*).

----------------------------------------------------------------------------------------------------------------------

Cómo Ejecutarlo

1. **Requisitos:** Tener instalado **Python 3.10 o superior** (compatible con Python 3.8+).
2. **Ejecución del proyecto completo:** Abre una terminal en la carpeta raíz del proyecto y ejecuta el siguiente comando:
   ```bash
   python main.py
-----------------------------------------------------------------------------

## Tabla de Responsabilidades (Integrante 4 - `notas_calculo.py`)

| Función | Archivo | Qué hace | Integrante |
--------------------------------------------------------
| `_leer_nota(actividad, porcentaje)` | `notas_calculo.py` | Solicita por teclado la calificación de una actividad y valida que sea un número decimal entre 0 y 100. | **Integrante 4 (Welington Aracena)** |
| `_leer_opcion(mensaje, minimo, maximo)` | `notas_calculo.py` | Lee y valida que la opción seleccionada en los menús sea un número entero dentro del rango permitido. | **Integrante 4 (Welington Aracena)** |
| `calcular_nota_final(notas, criterios)` | `notas_calculo.py` | Multiplica cada calificación obtenida por el porcentaje configurado en el Paso 1 y retorna la suma total redondeada. | **Integrante 4 (Welington Aracena)** |
| `determinar_estado_academico(nota_final)` | `notas_calculo.py` | Evalúa la nota final acumulada y retorna el estado `"Aprobado"` (≥70), `"Completivo"` (50–69.99) o `"Reprobado"` (<50). | **Integrante 4 (Welington Aracena)** |
| `digitar_calificaciones(datos, codigo_materia, matricula)` | `notas_calculo.py` | Pide al docente las notas de cada criterio de evaluación, invoca el motor automático de cálculo y guarda los resultados del estudiante. | **Integrante 4 (Welington Aracena)** |
| `_materias_del_docente(datos, id_docente)` | `notas_calculo.py` | Filtra y devuelve la lista de materias asignadas exclusivamente al docente que inició sesión. | **Integrante 4 (Welington Aracena)** |
| `_mostrar_lista_estudiantes(estudiantes, datos, codigo)` | `notas_calculo.py` | Recibe la lista de matrículas inscritas y muestra en pantalla cada estudiante junto con su nota actual o estado `"sin calificar"`. | **Integrante 4 (Welington Aracena)** |
| `menu_docente(datos, id_docente)` | `notas_calculo.py` | Muestra el submenú principal del docente con sus materias asignadas y permite elegir cuál gestionar. | **Integrante 4 (Welington Aracena)** |
| `_menu_estudiantes(datos, codigo, materia)` | `notas_calculo.py` | Muestra los estudiantes inscritos en la materia seleccionada y permite elegir a quién digitarle calificaciones. | **Integrante 4 (Welington Aracena)** |

----------------------------------------------------------------------------------------

## Ubicación de Conceptos de Programación en el Código (`notas_calculo.py`)

| Tema / Concepto | Archivo y Función | Cómo y dónde se aplica en el código |
----------------------------------------------------------------------------------
| **Bandera (Flag)** | `notas_calculo.py` → `_leer_nota()` | Variable booleana `nota_valida = False` que controla la repetición de la lectura y cambia a `True` únicamente cuando la calificación está entre `0` y `100`. |
| **Contador** | `notas_calculo.py` → `digitar_calificaciones()` y `_mostrar_lista_estudiantes()` | Variables `evaluaciones_registradas += 1` (cuenta cuántas actividades se calificaron) y `contador_est += 1` (numera a los estudiantes en el menú). |
| **Acumulador** | `notas_calculo.py` → `calcular_nota_final()` | Variable `total = 0.0` que acumula en cada iteración el peso ponderado de las notas mediante `total += notas.get(actividad, 0) * (porcentaje / 100)`. |
| **Ciclo `while`** | `notas_calculo.py` → `_leer_nota()`, `_leer_opcion()`, `menu_docente()`, `_menu_estudiantes()` | Se utiliza para mantener activos los submenús interactivos del docente y repetir la solicitud de datos hasta que la entrada sea válida. |
| **Ciclo `for`** | `notas_calculo.py` → `calcular_nota_final()`, `digitar_calificaciones()`, `_mostrar_lista_estudiantes()` | Recorre los criterios de evaluación y sus porcentajes para pedir/calcular las notas, así como la lista de matrículas inscritas en cada materia. |
| **Interrupción de ciclo** | `notas_calculo.py` → `_leer_nota()`, `menu_docente()`, `_menu_estudiantes()` | Uso de `continue` en `_leer_nota()` cuando ocurre un `ValueError` para reintentar la captura, y uso de `break` en los menús cuando el docente elige `0` para salir o volver. |
| **Listas como parámetro** | `notas_calculo.py` → `_mostrar_lista_estudiantes(estudiantes, ...)` | La función recibe directamente como primer parámetro la lista `estudiantes` (`["2024-0001", "2024-0002", ...]`) desde `_menu_estudiantes()` para recorrerla e imprimirla. |
| **Manejo de cadenas** | `notas_calculo.py` → `_leer_nota()`, `_leer_opcion()`, `digitar_calificaciones()` | Uso de `.strip()` para limpiar espacios, `.replace(",", ".")` para estandarizar decimales, `.isdigit()` para verificar enteros y `.upper()` en `matricula_limpia` para normalizar matrículas. |
---------------------------------------------------------
## Capturas de Pantalla del Programa en Ejecución






