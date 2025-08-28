# Programa 1: Búsqueda en Arreglo Multidimensional

# Matriz 3x3 de ejemplo
matriz = [
    [4, 7, 1],
    [9, 2, 8],
    [6, 3, 5]
]

# Función para buscar un valor en la matriz
def buscar_valor(matriz, valor):
    for i in range(len(matriz)):            # Recorre filas
        for j in range(len(matriz[i])):     # Recorre columnas
            if matriz[i][j] == valor:
                return (i, j)   # Devuelve posición (fila, columna)
    return None

# Programa principal
print("Matriz:")
for fila in matriz:
    print(fila)

valor = int(input("Ingrese el valor a buscar: "))
resultado = buscar_valor(matriz, valor)

if resultado:
    print(f"✅ El valor {valor} se encontró en la posición {resultado}")
else:
    print(f"❌ El valor {valor} no se encontró en la matriz")