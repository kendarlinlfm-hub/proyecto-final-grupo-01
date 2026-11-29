# proyecto-final-grupo-01
Proyecto 1: Sistema de control de calificaciones Un programa para que un profesor registre a los estudiantes de una sección, sus notas y obtenga las estadísticas del grupo.



Integrante #5 (Kendarlin Familia):

Esta parte se encarga de mostrar las notas y tambien de guardarlas en archivos.

Qué hace?:

ver_notas_estudiante(): muestra en pantalla las notas de un estudiante y tambien su promedio.
generar_boletin_txt(): guarda el boletín de un estudiante en un archivo con formato .txt.
mostrar_estadisticas_curso(): muestra el promedio de una materia, el porcentaje de aprobados y las notas más alta y más baja.
generar_acta_final_csv(): guarda las notas de una materia en un archivo con formato .csv.
menu_estudiante_padre(): menú para que el estudiante o el padre consulten las notas.

Cómo funciona?: Las funciones reciben las listas de estudiantes y de notas que calcula el Integrante 4. Estas no tienen datos escritos dentro, así que sirven para cualquier estudiante que se vaya a consultar dentro del programa.
--Ejemplo de ejecucion del programa:

<img width="962" height="544" alt="image" src="https://github.com/user-attachments/assets/5652da92-7f0d-4330-92eb-17763297bf6c" />

<img width="928" height="554" alt="image" src="https://github.com/user-attachments/assets/227f9152-8130-4b16-94db-0818d04801d1" />


integrante 3# Dariel Pichardo Tavera

El módulo usuarios_inscripciones.py gestiona el registro de personas y la carga académica del sistema modificando listas compartidas por parámetro, sin usar variables globales. A través de registrar_usuario() da de alta estudiantes, docentes y padres validando contraseñas y evitando IDs o nombres de usuario repetidos; con asignar_profesor_materia() vincula un único docente a cada sección creada en admin_config.py; y con inscribir_estudiante() matricula alumnos controlando el límite de seis materias y evitando duplicados en la misma asignatura. Todo el flujo se opera desde un menú interactivo protegido contra errores de entrada que además permite retirar inscripciones, llevar el acumulado de créditos y listar el resumen general en consola.

