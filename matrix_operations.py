import numpy as np
import math


def get_determinant(matrix):
    """Calculate the determinant of a matrix."""
    return round(np.linalg.det(matrix))


def check_invertibility(matrix, modulus=256):
    """Check whether a matrix has a modular inverse."""
    determinant = get_determinant(matrix)
    return math.gcd(determinant, modulus) == 1


def modular_inverse(matrix, modulus=256):
    """Calculate the inverse of a 2x2 matrix modulo 256."""
    matrix = np.array(matrix, dtype=int)

    a, b = matrix[0]
    c, d = matrix[1]

    determinant = (a * d - b * c) % modulus

    if math.gcd(determinant, modulus) != 1:
        raise ValueError("Matrix has no modular inverse.")

    determinant_inverse = pow(int(determinant), -1, modulus)

    adjoint = np.array([
        [d, -b],
        [-c, a]
    ])

    inverse = (determinant_inverse * adjoint) % modulus

    return inverse.astype(int)


def matrix_multiplication(matrix_a, matrix_b):
    """Multiply two matrices."""
    return np.dot(matrix_a, matrix_b)


def matrix_addition(matrix_a, matrix_b):
    """Add two matrices."""
    return np.add(matrix_a, matrix_b)


def matrix_transpose(matrix):
    """Find the transpose of a matrix."""
    return np.transpose(matrix)