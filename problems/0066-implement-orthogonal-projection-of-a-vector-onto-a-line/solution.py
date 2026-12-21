def orthogonal_projection(v, L):
    if len(v) != len(L):
        raise ValueError("Vectors v and L must have the same length.")
    lnorm_sq = 0
    for i in range(len(L)):
        lnorm_sq += L[i] * L[i]
    if lnorm_sq == 0:
        raise ValueError("Line direction vector L cannot be the zero vector.")
    dot = 0
    for i in range(len(v)):
        dot += v[i] * L[i]
    scale = dot / lnorm_sq
    result = []
    for i in range(len(L)):
        result.append(scale * L[i])
    return result
