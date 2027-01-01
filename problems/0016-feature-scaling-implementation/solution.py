import numpy as np
def feature_scaling(data: np.ndarray) -> (np.ndarray, np.ndarray):
    arr = np.asarray(data, dtype=float)
    mean = np.mean(arr, axis=0)
    std = np.std(arr, axis=0)
    safe_std = np.where(std == 0, 1.0, std)
    standardized_data = np.where(std == 0, 0.0, (arr - mean) / safe_std)
    col_min = np.min(arr, axis=0)
    col_max = np.max(arr, axis=0)
    col_range = col_max - col_min
    safe_range = np.where(col_range == 0, 1.0, col_range)
    normalized_data = np.where(col_range == 0, 0.0, (arr - col_min) / safe_range)
    return standardized_data, normalized_data
