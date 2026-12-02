"""
Ejercicio 3 — Transposición de inventario
Una empresa tiene el siguiente inventario:

Las filas representan semanas y las columnas representan productos.
"""

import numpy as np
inventario = np.array([
    [120, 80, 150],
    [100, 90, 130],
    [110, 85, 140],
    [115, 95, 160]
])

resumen = f"""
Realiza lo siguiente:
1. Transpone la matriz.
2. Guarda el resultado en inventario_transpuesto.
3. Muestra las dimensiones de ambas matrices.
4. Comprueba que las filas originales ahora sean columnas.
Objetivo: comprender la transposición y sus efectos sobre la estructura de los datos.
"""

print(resumen)