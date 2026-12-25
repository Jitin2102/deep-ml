import numpy as np

def compute_tf_idf(corpus, query):
    n = len(corpus)
    if n == 0 or not query:
        return [[] for _ in corpus]

    idf = {}
    for w in set(query):
        seen = sum(1 for doc in corpus if w in doc)
        idf[w] = float(np.log((n + 1) / (seen + 1)) + 1)

    out = []
    for doc in corpus:
        size = len(doc)
        if size == 0:
            out.append([0.0] * len(query))
            continue
        row = [round((doc.count(w) / size) * idf[w], 5) for w in query]
        out.append(row)
    return out
