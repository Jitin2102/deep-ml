import numpy as np

def scores(movies: np.ndarray, taste: np.ndarray) -> np.ndarray:
    return movies @ taste


