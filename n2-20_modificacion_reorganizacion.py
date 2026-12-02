"""
Ejercicio 5 — Reto integrador: reorganización de datos
Una empresa registra sus ventas de cuatro sucursales durante seis meses:
"""

import numpy as np

ventas = np.array([
    [1200, 1500, 1800, 1100],
    [1350, 1450, 1900, 1250],
    [1400, 1600, 2100, 1300],
    [1550, 1700, 2000, 1400],
    [1650, 1800, 2300, 1500],
    [1750, 1900, 2500, 1600]
])

resumen = f"""
Realiza lo siguiente:
1. Modifica las ventas del mes 2 de la sucursal 3 y establece el valor en 2500.
2. Modifica todas las ventas del mes 4 y aumenta cada una en 500.
3. Transforma la matriz para que tenga 4 filas y 6 columnas.
4. Obtén una matriz transpuesta de la matriz resultante.
5. Convierte la matriz transpuesta en un array unidimensional utilizando flatten().
Objetivo: combinar modificación de elementos, operaciones sobre filas, reorganización y transposición.
"""

print(resumen)

