import numpy as np
def matrix_rank(A: np.ndarray, tol: float = 1e-10) -> int:
    A = np.asarray(A, dtype=float)
    if A.ndim != 2:
        raise ValueError(f"Expected a 2D matrix, got {A.ndim}D array.")
    if A.size == 0:
        return 0
    singular_values = np.linalg.svd(A, compute_uv=False)
    return int(np.sum(singular_values > tol))
