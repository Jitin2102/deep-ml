import numpy as np
def flatten(A: np.ndarray) -> np.ndarray:
    """Row-major flatten of 2-D array A without reshape/ravel."""
    if A.size == 0:
        return np.array([], dtype=A.dtype)
    rows, cols = A.shape
    out = np.empty(rows * cols, dtype=A.dtype)
    for i in range(rows):
        for j in range(cols):
            out[i * cols + j] = A[i, j]
            
    return out
