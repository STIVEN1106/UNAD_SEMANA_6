# ==============================================================================
# Universidad Nacional Abierta y a Distancia (UNAD)
# Curso: Fundamentos de Programación (213022)
# Actividad: Fase 5 - Evaluación Final POA
# Estudiante: Stiven Javier Colón Alandete
# Problema 1: Evaluación del nivel de compromiso de sesiones de clientes
# ==============================================================================


def clasificar_compromiso(duracion_segundos, numero_clics):
    """Evalúa la duración y los clics de una sesión para determinar

    el nivel de compromiso del cliente.
    """
    if duracion_segundos > 180 and numero_clics > 8:
        return "Alto"
    elif duracion_segundos < 60 or numero_clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(matriz_sesiones):
    """Recorre la matriz de sesiones y muestra en pantalla el reporte

    con el ID del cliente y su clasificación final.
    """
    print("=" * 48)
    print("   INFORME DE COMPROMISO DE SESIONES DIGITALES")
    print("=" * 48)
    print(f"{'ID DEL CLIENTE':<20} | {'NIVEL DE COMPROMISO':<22}")
    print("-" * 48)

    # Estructura repetitiva para recorrer cada fila de la matriz
    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        # Llamado a la función de lógica de negocio
        nivel = clasificar_compromiso(duracion, clics)

        print(f"{id_cliente:<20} | {nivel:<22}")

    print("=" * 48)


def main():
    # Matriz inicial con 6 sesiones (supera el mínimo requerido de 5)
    # Formato por fila: [ID del Cliente, Duración en segundos, Número de clics]
    sesiones_clientes = [
        ["CLI-101", 240, 12],  # Cumple Alto (>180s y >8 clics)
        ["CLI-102", 45, 5],  # Cumple Bajo (<60s)
        ["CLI-103", 120, 6],  # Cumple Medio (caso intermedio)
        ["CLI-104", 300, 2],  # Cumple Bajo (<3 clics, aunque duración > 180)
        ["CLI-105", 180, 8],  # Cumple Medio (valores límite exactos: no son >)
        ["CLI-106", 195, 10],  # Cumple Alto (>180s y >8 clics)
    ]

    # Ejecutar el reporte
    generar_informe(sesiones_clientes)


# Punto de entrada del programa
if __name__ == "__main__":
    main()