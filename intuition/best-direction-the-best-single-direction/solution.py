import numpy as np
def main_direction(points):
    pts = np.asarray(points, dtype=float)
    centered = pts - pts.mean(axis=0)
    scatter = centered.T @ centered
    eigenvalues, eigenvectors = np.linalg.eigh(scatter)
    return eigenvectors[:, np.argmax(eigenvalues)]

