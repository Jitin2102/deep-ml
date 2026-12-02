def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    if not matrix or not matrix[0]:
        raise ValueError("Matrix cannot be empty")

    if mode == 'column':
        cols = len(matrix[0])
        means = []
        for j in range(cols):
            col_sum = sum(matrix[i][j] for i in range(len(matrix)))
            means.append(col_sum / len(matrix))
        return means

    elif mode == 'row':
        means = [sum(row) / len(row) for row in matrix]
        return means

    else:
        raise ValueError("Mode must be 'row' or 'column'")
