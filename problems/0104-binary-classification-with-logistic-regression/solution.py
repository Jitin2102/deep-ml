import numpy as np

def predict_logistic(X: np.ndarray, weights: np.ndarray, bias: float) -> np.ndarray:
    X = np.asarray(X, dtype=float)
    weights = np.asarray(weights, dtype=float).ravel()
    if X.ndim == 1:
        X = X.reshape(1, -1)
    z = X @ weights + bias ## log - odds
    probs = 1 / (1 + np.exp(-z)) ## sigmoid
    return (probs >= 0.5).astype(int)

