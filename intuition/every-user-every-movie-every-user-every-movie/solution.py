import numpy as np

def all_scores(movies: np.ndarray, tastes: np.ndarray) -> np.ndarray:
    return movies @ tastes

