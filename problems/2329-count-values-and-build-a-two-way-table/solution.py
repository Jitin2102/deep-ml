import pandas as pd

def count_plans(df):
    counts = df["plan"].value_counts().sort_index()
    shares = counts / counts.sum()
    table = pd.crosstab(df["plan"], df["channel"])
    return counts, shares, table
