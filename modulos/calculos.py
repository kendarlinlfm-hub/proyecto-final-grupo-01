NOTA_MINIMA_APROBACION = 70

nombres = ["ALEXANDRA", "CARLA", "OSCAR", "DANNY"]
notas = [
    [70,68.9,75,50],
    [80,73,88,89],
    [90,92,98,99],
    [86,88,79,85]
]
print(len(nombres), len(notas))

def calcular_promedio(notas_estudiante):
    # Qué hace: Calcula las 4 notas de los estudiantes
    # Recibe: Las 4 notas de los estudiantes para calcular
    # Retorna: El resultado de la suma de las 4 notas de los estudiantes
    suma = 0
    for nota in notas_estudiante:
        suma = suma + nota
    return suma / len(notas_estudiante)


def calcular_estadisticas(nombres, notas):
    # Qué hace: ...
    # Recibe: ...
    # Retorna: ...
    suma_promedios = 0
    aprobados = 0
    mayor = calcular_promedio(notas[0])
    nombre_mayor = nombres[0]
    menor = calcular_promedio(notas[0])
    nombre_menor = nombres[0]
    for i in range(len(notas)):
        promedio = calcular_promedio(notas[i])
        suma_promedios = suma_promedios + promedio
        if promedio >= NOTA_MINIMA_APROBACION:
            aprobados = aprobados + 1
        if promedio > mayor:
            mayor = promedio
            nombre_mayor = nombres[i]
        if promedio < menor:
            menor = promedio
            nombre_menor = nombres[i]

    promedio_general = suma_promedios / len(notas)
    porcentaje = aprobados / len(notas) *100

    print("Promedio general: ", promedio_general)
    print("Aprobados: ", aprobados)
    print("Porcentaje de aprobados: ", porcentaje)
    print("Nota mas alta: ", nombre_mayor, mayor)
    print("Nota mas baja: ", nombre_menor, menor)


calcular_estadisticas(nombres, notas)




