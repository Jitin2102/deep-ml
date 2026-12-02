import numpy as np

def descriptive_statistics(data: list | np.ndarray) -> dict:
    
    arr = np.array(data)
    m  = np.mean(arr)
    me = np.median(arr)
    values, counts = np.unique(arr, return_counts=True)
    mo = values[np.argmax(counts)]
    v = np.var(arr)
    st = np.std(arr)
    p25,p50,p75 = np.percentile(arr,[25,50,75])
    iqr = p75 - p25
    return {
        'mean':m,
        'median':me,
        'mode' : mo,
        'variance' : v,
        'standard_deviation' : st,
        '25th_percentile': p25,
        '50th_percentile' : p50, 
        '75th_percentile':p75,
        'interquartile_range' : iqr
    }