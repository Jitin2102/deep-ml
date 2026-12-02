import numpy as np
def matrix_determinant_and_trace(matrix: list[list[float]]) -> tuple[float, float]:
    
    arr= np.array(matrix)
    det = np.linalg.det(arr)
    tr = np.trace(arr)
    return (det ,tr)