import numpy as np
def similarity(search, doc):
    search = np.asarray(search, dtype=float)
    doc = np.asarray(doc, dtype=float)
    return np.dot(search, doc) / (np.linalg.norm(search) * np.linalg.norm(doc))

