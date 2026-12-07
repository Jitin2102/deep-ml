import numpy as np
def average_speed(speeds):
    speeds = np.asarray(speeds, dtype=float)
    return float(len(speeds) / np.sum(1.0 / speeds))

