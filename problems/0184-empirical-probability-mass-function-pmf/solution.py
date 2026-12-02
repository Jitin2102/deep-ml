import numpy as np

def empirical_pmf(samples: list | np.ndarray) -> list[tuple]:
    arr = np.asarray(samples)
    if arr.size == 0:
        return []
    vals, cnts = np.unique(arr, return_counts=True)
    probs = cnts / arr.size
    return list(zip(vals.tolist(), probs.tolist()))

