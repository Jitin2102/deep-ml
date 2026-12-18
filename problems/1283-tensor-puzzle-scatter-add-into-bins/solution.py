import numpy as np

def scatter_add(values: np.ndarray, indices: np.ndarray, n_bins: int) -> np.ndarray:
    mask = np.arange(n_bins)[:, None] == indices[None, :]
    return (mask @ values).astype(values.dtype, copy=False)

