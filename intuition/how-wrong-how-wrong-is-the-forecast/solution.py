import numpy as np

def wrongness(forecast, actual):
    forecast = np.asarray(forecast, dtype=float)
    actual = np.asarray(actual, dtype=float)
    return float(np.sqrt(np.mean((forecast - actual) ** 2)))




