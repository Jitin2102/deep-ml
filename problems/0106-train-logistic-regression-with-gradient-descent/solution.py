import numpy as np
def _sigmoid(z: np.ndarray) -> np.ndarray:
    z = np.clip(z, -500.0, 500.0)
    return 1.0 / (1.0 + np.exp(-z))

def train_logreg(X: np.ndarray,y: np.ndarray,learning_rate: float,iterations: int) -> tuple[list[float], list[float]]: 
    X = np.asarray(X, dtype=np.float64)
    if X.ndim == 1:
        X = X.reshape(-1, 1)
    y = np.asarray(y, dtype=np.float64).reshape(-1)
    Xb = np.hstack([np.ones((X.shape[0], 1), dtype=np.float64), X])
    w = np.zeros(Xb.shape[1], dtype=np.float64)
    losses = []
    eps = 1e-15
    for _ in range(iterations):
        logits = Xb @ w
        probs = _sigmoid(logits)
        probs_clipped = np.clip(probs, eps, 1.0 - eps)
        loss = -np.sum(y * np.log(probs_clipped) + (1.0 - y) * np.log(1.0 - probs_clipped))
        losses.append(round(float(loss), 4))
        grad = Xb.T @ (probs - y)
        w -= learning_rate * grad
    weights = [round(float(val), 4) for val in w]
    return weights, losses
