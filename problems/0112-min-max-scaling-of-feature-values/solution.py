def min_max(x: list[float]) -> list[float]:
    x_min = min(x)
    x_max = max(x) 
    normalized = []
    for i in x:
        inorm = (i - x_min)/(x_max - x_min)
        normalized.append(inorm)
    return normalized