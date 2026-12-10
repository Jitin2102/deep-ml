import pandas as pd


def first_look(df: pd.DataFrame) -> tuple[tuple[int, int], pd.DataFrame]:
    """Return (shape, summary) where summary has one row per column of df."""
    summary = pd.DataFrame({
        "column": df.columns.tolist(),
        "dtype": df.dtypes.astype(str).tolist(),
        "missing": df.isna().sum().tolist(),
        "unique": df.nunique().tolist(),
    })
    return df.shape, summary