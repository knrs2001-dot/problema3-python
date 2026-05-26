# Problema 3 - Auditoría de Inventario

# Matriz con la información de los artículos
inventario = [
    ["A001", "Mouse", 3, 10],
    ["A002", "Teclado", 15, 10],
    ["A003", "Monitor", 2, 5],
    ["A004", "USB", 20, 15],
    ["A005", "Audifonos", 1, 8]
]

# Función para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# Título del reporte
print("======================================")
print("   REPORTE DE REABASTECIMIENTO")
print("======================================\n")

# Recorrer la matriz
for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # Llamar la función
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    # Mostrar resultados
    print("Código:", codigo)
    print("Artículo:", nombre)
    print("Stock Actual:", stock_actual)
    print("Stock Mínimo:", stock_minimo)
    print("Cantidad a Solicitar:", cantidad_pedir)
    print("--------------------------------------")