import numpy as np

def diff(a: np.ndarray) -> np.ndarray:
    a = np.asarray(a)
    out = np.empty_like(a)
    out[0] = a[0]
    out[1:] = a[1:] - a[:-1]
    return out
