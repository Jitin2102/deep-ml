import numpy as np

def outer(a, b):
    a = np.asarray(a)
    b = np.asarray(b)
    return a[:, None] * b[None, :]

