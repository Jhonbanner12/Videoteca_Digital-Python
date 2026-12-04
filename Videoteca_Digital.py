"""
Videoteca Digital: Evaluación de popularidad y actualidad.
Curso: Fundamentos de Programación (213022) - Fase 5
Problema 4: Videoteca Digital.
"""

def contar_titulos_destacados(
    catalogo: list[list],
    umbral_calificacion: float,
    anio_limite: int,
) -> int:
    """Cuenta cuántos títulos cumplen calificación >= umbral y año >= año límite."""
    contador = 0
    for fila in catalogo:
        _titulo = fila[0]
        anio = fila[1]
        calificacion = fila[2]
        _genero = fila[3]

        if calificacion >= umbral_calificacion and anio >= anio_limite:
            contador += 1
    return contador


def mostrar_catalogo(catalogo: list[list]) -> None:
    """Muestra los títulos registrados en la matriz del catálogo."""
    print("=== CATÁLOGO DE LA VIDEOTECA ===")
    for titulo, anio, calificacion, genero in catalogo:
        print(f"- {titulo} ({anio}) | Calificación: {calificacion}/10 | Género: {genero}")
    print()


def main() -> None:
    # Matriz con al menos 7 títulos: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
    catalogo = [
        ["Dune: Parte Dos", 2024, 8.8, "Ciencia ficción"],
        ["Oppenheimer", 2023, 8.5, "Drama"],
        ["Spider-Man: A través del Spider-Verso", 2023, 8.7, "Animación"],
        ["El Padrino", 1972, 9.2, "Crimen"],
        ["Barbie", 2023, 7.0, "Comedia"],
        ["The Batman", 2022, 7.8, "Acción"],
        ["Parasite", 2019, 8.6, "Suspenso"],
        ["La llegada", 2016, 8.0, "Ciencia ficción"],
    ]

    umbral_calificacion = 8.5
    anio_limite = 2022

    mostrar_catalogo(catalogo)
    total = contar_titulos_destacados(catalogo, umbral_calificacion, anio_limite)

    print(
        f"Criterios aplicados -> Calificación >= {umbral_calificacion} "
        f"y Año >= {anio_limite}"
    )
    print(f"Total de títulos que cumplen ambos criterios: {total}")

    input("\nPresiona Enter para salir...")

if __name__ == "__main__":
    main()
