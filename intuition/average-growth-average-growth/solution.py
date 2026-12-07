import numpy as np

def average_growth(factors):
    factors = np.asarray(factors, dtype=float)
    return float(np.exp(np.mean(np.log(factors))))

