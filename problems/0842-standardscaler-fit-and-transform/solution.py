import numpy as np
def standard_scaler(X_train: np.ndarray, X_test: np.ndarray) -> np.ndarray:
    X_train = np.asarray(X_train, dtype=np.float64)
    X_test = np.asarray(X_test, dtype=np.float64)
    mean = np.mean(X_train, axis=0)
    std = np.std(X_train, axis=0, ddof=0)
    safe_std = np.where(std == 0.0, 1.0, std)

    return (X_test - mean) / safe_std

