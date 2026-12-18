import numpy as np

def sequence_mask(values, lengths):
    cols = np.arange(values.shape[1])   
    rows = lengths.reshape(-1, 1)       
    mask = cols < rows                  
    return values * mask               