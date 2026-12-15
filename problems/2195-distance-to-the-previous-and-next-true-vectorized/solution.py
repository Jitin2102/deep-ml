import numpy as np

def true_distances(mask) -> dict[str, list]:
    arr = np.asarray(mask, dtype=bool)
    is_1d = arr.ndim == 1
    rows = [arr] if is_1d else arr
    prev_all, next_all = [], []

    for row in rows:
        n = len(row)
        prev = [-1] * n
        nxt = [-1] * n

        # Left-to-right pass for previous True
        last = -1
        for i in range(n):
            if row[i]:
                last = i
            if last != -1:
                prev[i] = i - last

        # Right-to-left pass for next True
        last = -1
        for i in range(n - 1, -1, -1):
            if row[i]:
                last = i
            if last != -1:
                nxt[i] = last - i
        prev_all.append(prev)
        next_all.append(nxt)
    return {
        "prev": prev_all[0] if is_1d else prev_all,
        "next": next_all[0] if is_1d else next_all,
    }
