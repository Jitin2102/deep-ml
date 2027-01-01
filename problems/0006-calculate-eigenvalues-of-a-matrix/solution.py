def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    trace = matrix[0][0] + matrix[1][1]
    det = matrix[0][0]* matrix[1][1] - matrix[0][1] * matrix[1][0]
    D = (trace ** 2 - 4 * det )** 0.5
    eigenvalues = [(trace + D) / 2,(trace - D) / 2]
    return eigenvalues