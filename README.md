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

integrante 4# Welington Aracena

El módulo notas_calculo.py se encarga de la evaluación académica y del motor automático de calificaciones, trabajando con los datos recibidos por parámetro sin utilizar variables globales. Por medio de menu_docente() despliega un submenú interactivo donde el profesor revisa sus materias asignadas y elige al alumno a evaluar; con digitar_calificaciones() solicita cada nota verificando que sean números válidos entre 0 y 100; mediante calcular_nota_final() pondera cada calificación según el porcentaje establecido en la configuración inicial para obtener el acumulado total; y con determinar_estado_academico() clasifica automáticamente al estudiante como "Aprobado", "Completivo" o "Reprobado", dejando el registro guardado y protegido frente a entradas erróneas para su consulta en consola.

<img width="1279" height="528" alt="image" src="https://github.com/user-attachments/assets/8a2859e2-3073-46e4-a870-7fed7d4bb097" />




