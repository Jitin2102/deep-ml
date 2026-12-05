import numpy as np
def shadow(arrow, direction):
    arrow = np.asarray(arrow, dtype=float)
    direction = np.asarray(direction, dtype=float)
    return float((arrow @ direction) / np.linalg.norm(direction))
