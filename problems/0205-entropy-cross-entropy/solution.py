import numpy as np

def entropy_and_cross_entropy(P: list[float], Q: list[float]) -> tuple[float, float]:
    P = np.array(P)
    Q = np.array(Q)
    entropy = 0.0
    for i in P:
        if i > 0:
            entropy += (i * np.log(i))
    cross_entropy = 0.0
    for i,j in zip(P,Q):
        if i > 0:
            cross_entropy += (i * np.log(j))
    if i == 0:
        return (0.0 ,round(float(-1 * cross_entropy),6) )
    return (round(float(-1 * entropy),6),round(float(-1 * cross_entropy),6)) 