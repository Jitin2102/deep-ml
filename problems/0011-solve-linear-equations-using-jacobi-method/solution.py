import numpy as np

def solve_jacobi(A: np.ndarray, b: np.ndarray, n: int) -> list[float]:
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)

    x = np.zeros_like(b, dtype=float)
    D = np.diag(A)
    R = A - np.diagflat(D)

    for _ in range(n):
        x = (b - np.dot(R, x)) / D

    return np.round(x, 4).tolist()