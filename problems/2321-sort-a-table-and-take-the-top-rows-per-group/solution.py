import pandas as pd


def top_products_per_store(df: pd.DataFrame, n: int) -> pd.DataFrame:
    """Return the top n best-selling products per store."""
    sorted_df = df.loc[:, ["store", "product", "units"]].sort_values(
        by=["store", "units", "product"],
        ascending=[True, False, True],
    )
    return sorted_df.groupby("store", sort=False).head(n).copy()