import numpy as np
def best_slope(xs, ys):
    xs = np.asarray(xs, dtype=float)
    ys = np.asarray(ys, dtype=float)
    return float((xs @ ys) / (xs @ xs))

