import numpy as np

def random_split(data: np.ndarray, train_frac: float, validation_frac: float, seed: int = 123) -> list:
    if not (0 <= train_frac and 0 <= validation_frac and train_frac + validation_frac <= 1.0):
        raise ValueError("Invalid split fractions.")

    shuffled = np.random.default_rng(seed).permutation(data)
    train_end = int(len(data) * train_frac)
    val_end = train_end + int(len(data) * validation_frac)

    return np.split(shuffled, [train_end, val_end])

