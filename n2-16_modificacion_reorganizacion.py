"""
Ejercicio 1 — Modificación de calificaciones
Una institución tiene las siguientes calificaciones:
"""

import numpy as np

calificaciones = np.array([12, 15, 18, 14, 16, 11, 19, 13])

original = calificaciones.copy()

calificaciones_finales = calificaciones.copy()

# Modificación individual
calificaciones_finales[1] = 17

# Modificación múltiple
calificaciones_finales[[0, 3, 6]] = 20

print("Array original:", original)
print("Array modificado:", calificaciones_finales)

resumen = f"""
Realiza lo siguiente:
1. Cambia la segunda calificación por 17.
{calificaciones_finales[1]}

2. Cambia las calificaciones de los índices 0, 3 y 6 por 20.
{calificaciones_finales[[0, 3, 6]]}

3. Guarda el resultado en una variable llamada calificaciones_finales.
{calificaciones_finales}

4. Muestra el array original y el modificado.
{original}

Objetivo: practicar la modificación individual y múltiple de elementos.
"""

print(resumen)
