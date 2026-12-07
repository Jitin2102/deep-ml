# --- cell 1 ---
import numpy as np
def normalize(x):
    x = np.asarray(x, dtype=np.float64)
    eps = 1e-8
    rms = np.sqrt(np.mean(x ** 2, axis=-1, keepdims=True) + eps)
    return 1.8 * (x / rms)