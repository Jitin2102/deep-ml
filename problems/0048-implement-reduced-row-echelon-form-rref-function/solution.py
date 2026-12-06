import numpy as np

def rref(matrix, tol=1e-10):
    A = np.array(matrix, dtype=np.float64, copy=True)
    if A.size == 0:
        return A
    r, c = A.shape
    pivotRow = 0
    for j in range(c):
        if pivotRow >= r:
            break
        max_r = pivotRow + int(np.argmax(np.abs(A[pivotRow:, j])))
        if abs(A[max_r, j]) <= tol:
            A[pivotRow:, j] = 0.0
            continue
        if max_r != pivotRow:
            A[[pivotRow, max_r]] = A[[max_r, pivotRow]]
        A[pivotRow] = A[pivotRow] / A[pivotRow, j]
        for row in range(r):
            if row != pivotRow and abs(A[row, j]) > tol:
                A[row] -= A[row, j] * A[pivotRow]
        pivotRow += 1
    A[np.abs(A) <= tol] = 0.0
    return A

