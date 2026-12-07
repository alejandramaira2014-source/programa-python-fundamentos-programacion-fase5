# ==========================================================
# Problema 1: Evaluación del nivel de compromiso de sesiones
# Curso: Fundamentos de Programación (213022) - UNAD
# ==========================================================


def clasificar_compromiso(duracion, clics):
    """
    Clasifica el compromiso de una sesión.

    Parámetros:
        duracion (int): duración de la sesión en segundos
        clics (int): número de clics realizados

    Retorna:
        str: "Alto", "Medio" o "Bajo"
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe(sesiones):
    """Recorre la matriz e imprime el ID y la clasificación de cada sesión."""
    print("=" * 40)
    print("   INFORME DE COMPROMISO DE SESIONES")
    print("=" * 40)
    print(f"{'ID Cliente':<15}{'Compromiso':<15}")
    print("-" * 40)

    for fila in sesiones:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15}{nivel:<15}")

    print("=" * 40)


def main():
    # Matriz de datos: [ID del Cliente, Duración (segundos), Número de clics]
    sesiones = [
        [101, 250, 12],  # Alto
        [102, 120, 5],   # Medio
        [103, 45, 10],   # Bajo (duración < 60)
        [104, 200, 2],   # Bajo (clics < 3)
        [105, 90, 6],    # Medio
        [106, 180, 9],   # Medio (duración no es > 180)
        [107, 300, 8],   # Medio (clics no es > 8)
    ]

    mostrar_informe(sesiones)


if __name__ == "__main__":
    main()
