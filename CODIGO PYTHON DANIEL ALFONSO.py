# Fase 5 - Evaluación Final POA
# Curso: Fundamentos de Programación 
# Grupo: 213022_55
# Problema 3: Inventario - artículos que necesitan reabastecimiento
# Centro: Centro de Educación Abierta y a Distancia  Zona Caribe (ZCAR)
# Matriz de inventario
# Formato de cada fila: [Código, Nombre, Stock actual, Stock mínimo requerido]

inventario = [
    ["A001", "Cuaderno",     20, 30],
    ["A002", "Lapicero",     50, 40],
    ["A003", "Borrador",      5, 15],
    ["A004", "Regla",        12, 12],
    ["A005", "Marcador",      0, 25],
    ["A006", "Calculadora",   3,  8],
]


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve la cantidad exacta que se debe pedir de un artículo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def mostrar_reporte(matriz):
    """Recorre la matriz y muestra el nombre de cada artículo y lo que hay que pedir."""
    print("=" * 40)
    print("      REPORTE DE REABASTECIMIENTO")
    print("=" * 40)
    print(f"{'Artículo':<20}{'Cantidad a pedir':>18}")
    print("-" * 40)

    articulos_a_pedir = 0

    for fila in matriz:
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<20}{cantidad:>18}")

        if cantidad > 0:
            articulos_a_pedir += 1

    print("-" * 40)
    print(f"Artículos que se deben reabastecer: {articulos_a_pedir}")


# Programa principal
mostrar_reporte(inventario)