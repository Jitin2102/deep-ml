import numpy as np
def oddness(value, readings):
    readings = np.asarray(readings)
    typical = np.median(readings)
    typical_gap = np.median(np.abs(readings - typical))
    return (value - typical) / typical_gap
