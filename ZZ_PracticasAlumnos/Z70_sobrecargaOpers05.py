class Matriz:
    def __init__(self, datos):
        self.datos = datos

    def __str__(self):
        return "\n".join([" ".join(map(str, fila)) for fila in self.datos])

    def __mul__(self, otra_matriz):
        filas_self = len(self.datos)
        columnas_self = len(self.datos[0])
        filas_otra = len(otra_matriz.datos)
        columnas_otra = len(otra_matriz.datos[0])

        if columnas_self != filas_otra:
            raise ValueError("Las matrices no son compatibles para la multiplicación")

        resultado = [[0 for _ in range(columnas_otra)] for _ in range(filas_self)]
        for i in range(filas_self):
            for j in range(columnas_otra):
                for k in range(columnas_self):
                    resultado[i][j] += self.datos[i][k] * otra_matriz.datos[k][j]
        return Matriz(resultado)

# Ejemplo de uso
matriz1 = Matriz([[1, 2], [3, 4]])
matriz2 = Matriz([[5, 6], [7, 8]])
producto = matriz1 * matriz2
print(producto)
# Salida:
# 19 22
# 43 50