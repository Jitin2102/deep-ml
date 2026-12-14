import pandas as pd
def count_by_band(df, edges, labels):
    bands = pd.cut(df['age'], bins=edges, labels=labels, right=False)
    return (
        df.assign(band=bands).groupby('band', observed=False).size().reset_index(name='count')
    )
