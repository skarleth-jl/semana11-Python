# Programa 2: Ordenación de Arreglo Multidimensional

# Matriz 3x3 de ejemplo
matriz = [
    [10, 4, 8],
    [3, 15, 7],
    [12, 1, 6]
]

# Algoritmo Bubble Sort para ordenar una fila
def bubble_sort(fila):
    n = len(fila)
    for i in range(n):
        for j in range(0, n-i-1):
            if fila[j] > fila[j+1]:
                fila[j], fila[j+1] = fila[j+1], fila[j]
    return fila

# Programa principal
print("Matriz original:")
for fila in matriz:
    print(fila)

fila_index = int(input("Ingrese el número de fila a ordenar (0-2): "))
if 0 <= fila_index < len(matriz):
    matriz[fila_index] = bubble_sort(matriz[fila_index])

    print("\nMatriz con la fila ordenada:")
    for fila in matriz:
        print(fila)
else:
    print("❌ Número de fila inválido. Debe estar entre 0 y 2.")