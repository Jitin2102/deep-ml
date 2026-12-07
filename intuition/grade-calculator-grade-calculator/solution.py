import numpy as np
def final_grade(scores, weights):
    scores = np.asarray(scores, dtype=float)
    weights = np.asarray(weights, dtype=float)
    return float((scores @ weights) / np.sum(weights))

