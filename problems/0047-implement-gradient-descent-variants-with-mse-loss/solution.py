import numpy as np


def gradient_descent(
    X, y, weights, learning_rate, n_epochs, batch_size=1, method="batch"
):
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)
    w = np.asarray(weights, dtype=float).copy()
    m = X.shape[0]

    if method == "batch":
        step = m
    elif method == "stochastic":
        step = 1
    elif method in ("mini_batch", "mini-batch"):
        step = batch_size
    else:
        raise ValueError(f"Unknown method: {method}")

    for _ in range(n_epochs):
        for i in range(0, m, step):
            X_b = X[i : i + step]
            y_b = y[i : i + step]
            k = X_b.shape[0]
            g = (2.0 / k) * (X_b.T @ (X_b @ w - y_b))
            w = w - learning_rate * g

    return w

