import math
def phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))
def phi_inv(p):
    low, high = -8, 8
    for _ in range(100):
        mid = (low + high) / 2
        if phi(mid) < p:
            low = mid
        else:
            high = mid
    return (low + high) / 2
def calculate_power(effect_size: float, sample_size_per_group: int,alpha: float = 0.05, two_tailed: bool = True) -> float:

    lam = effect_size * math.sqrt(sample_size_per_group / 2)
    def phi(x):
        return 0.5 * (1 + math.erf(x / math.sqrt(2)))
    zc = phi_inv(1 - alpha / 2) if two_tailed else phi_inv(1 - alpha)
    if two_tailed:
        power = 1 - phi(zc - lam) + phi(-zc - lam)
    else:
        power = 1 - phi(zc - lam)
    return round(power,4)

