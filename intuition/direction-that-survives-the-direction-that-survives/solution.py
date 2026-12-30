import numpy as np
def settle(rule, start, tol=1e-12, max_steps=10_000):
    rule = np.asarray(rule, dtype=float)
    pond = np.asarray(start, dtype=float)
    total = pond.sum()
    if total == 0:
        return np.zeros_like(pond), 0.0
    mix = pond / total
    growth = 0.0
    for _ in range(max_steps):
        nxt = rule @ mix
        growth = nxt.sum()
        if growth == 0:
            return np.zeros_like(mix), 0.0
        next_mix = nxt / growth
        if np.allclose(next_mix, mix, atol=tol, rtol=0.0):
            return next_mix, float(growth)
        mix = next_mix
    return mix, float(growth)

