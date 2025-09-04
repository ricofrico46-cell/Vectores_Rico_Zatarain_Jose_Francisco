import numpy as np


def rotar_vector_3D(vector, angulo_grados, eje='z'):
    """
    Rota un vector en 3D usando matrices de rotación.

    Parámetros:
        vector: np.array -> El vector a rotar (3D).
        angulo_grados: float -> Ángulo de rotación en grados.
        eje: str -> 'x', 'y', o 'z'.

    Retorna:
        np.array -> Vector rotado.
    """
    angulo = np.radians(angulo_grados)  # convertir a radianes

    if eje == 'x':
        R = np.array([
            [1, 0, 0],
            [0, np.cos(angulo), -np.sin(angulo)],
            [0, np.sin(angulo), np.cos(angulo)]
        ])
    elif eje == 'y':
        R = np.array([
            [np.cos(angulo), 0, np.sin(angulo)],
            [0, 1, 0],
            [-np.sin(angulo), 0, np.cos(angulo)]
        ])
    elif eje == 'z':
        R = np.array([
            [np.cos(angulo), -np.sin(angulo), 0],
            [np.sin(angulo), np.cos(angulo), 0],
            [0, 0, 1]
        ])
    else:
        raise ValueError("El eje debe ser 'x', 'y' o 'z'")

    return R.dot(vector)  # Multiplicación matricial


# === Programa principal ===
print("=== Rotación de vectores en 3D ===")

x = float(input("Introduce la componente x del vector: "))
y = float(input("Introduce la componente y del vector: "))
z = float(input("Introduce la componente z del vector: "))
v = np.array([x, y, z])

angulo = float(input("Introduce el ángulo de rotación en grados: "))
eje = input("Introduce el eje de rotación (x, y, z): ").lower()

v_rotado = rotar_vector_3D(v, angulo, eje=eje)

print("\nVector original:", v)
print("Vector rotado alrededor del eje", eje, ":", v_rotado)

