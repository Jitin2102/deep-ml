### numpy implementation of k-fold cross validation
import numpy as np
def k_fold_cross_validation(n_samples: int, k: int = 5, shuffle: bool = True) -> list[tuple[list[int], list[int]]]:
        idx  = np.arange(n_samples)
        if shuffle:
            np.random.shuffle(idx)
        folds = np.array_split(idx,k)
        splits = []
        for i in range(k):
            test = folds[i].tolist()
            train = np.concatenate(folds[:i] + folds[i+1:]).tolist()
            splits.append((train,test))
        return splits