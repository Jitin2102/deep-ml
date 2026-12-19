import random
def rows_for(judge, n_rows):
    rng = random.Random(judge)
    return rng.choices(range(n_rows), k=n_rows)
