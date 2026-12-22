import numpy as np

def calculate_auc(y_true, y_scores):
    y_true = np.asarray(y_true)
    y_scores = np.asarray(y_scores, dtype=float)
    pos = np.sum(y_true == 1)
    neg = np.sum(y_true == 0)
    if pos == 0 or neg == 0:
        return 0.0
    # Sort by score
    order = np.argsort(y_scores)
    scores = y_scores[order]
    labels = y_true[order]
    # Average ranks for ties
    n = len(scores)
    ranks = np.zeros(n, dtype=float)
    i = 0
    while i < n:
        j = i
        while j + 1 < n and scores[j + 1] == scores[i]:
            j += 1
        avg_rank = (i + j) / 2.0 + 1
        ranks[i:j + 1] = avg_rank
        i = j + 1
    # Compute AUC from positive ranks
    rank_sum = np.sum(ranks[labels == 1])
    return float((rank_sum - pos * (pos + 1) / 2) / (pos * neg))
