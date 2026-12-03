import numpy as np

def l2_normalize(x: np.ndarray, axis: int = -1, eps: float = 1e-12) -> list:
    x = np.asarray(x, dtype=float)
    norms = np.linalg.norm(x, axis=axis, keepdims=True)
    return (x / (norms + eps)).tolist()
