import numpy as np
def cumsum(a):
    a = np.asarray(a)
    out = np.empty_like(a)
    total = 0
    for i, val in enumerate(a):
        total += val
        out[i] = total
    return out
