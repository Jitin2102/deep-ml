import numpy as np

def bincount(a: np.ndarray, n_bins: int) -> np.ndarray:
    counts = np.zeros(n_bins, dtype=int)
    np.add.at(counts, a, 1)
    return counts

