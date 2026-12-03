import numpy as np

def pairwise_cosine_similarity(X):
    X = np.asarray(X, dtype=float)
    norms = np.linalg.norm(X, axis=1, keepdims=True)
    X_norm = np.divide(X, norms, out=np.zeros_like(X), where=norms != 0)

    S = X_norm @ X_norm.T
    nonzero_mask = (norms.ravel() != 0)
    np.fill_diagonal(S, np.where(nonzero_mask, 1.0, 0.0))
    return np.round(S, 4).tolist()