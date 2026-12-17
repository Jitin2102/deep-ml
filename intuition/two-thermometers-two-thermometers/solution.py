import numpy as np
def best_guess(readings, wobbles):
    readings = np.asarray(readings, dtype=float)
    wobbles = np.asarray(wobbles, dtype=float)
    weights = 1.0 / (wobbles**2)
    return np.sum(weights * readings) / np.sum(weights)

