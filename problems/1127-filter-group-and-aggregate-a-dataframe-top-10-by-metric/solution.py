import pandas as pd

def solution(df):
    selected = df[df["status"] == 'completed'].copy()
    grouped = selected.groupby('region',as_index = False)['amount'].sum()
    return  grouped.sort_values(by="amount", ascending=False).head(10)
