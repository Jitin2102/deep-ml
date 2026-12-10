import pandas as pd


def select_orders(
    df: pd.DataFrame, countries: list[str], low: float, high: float
) -> pd.DataFrame:
    """Return order_id, country, amount for the orders that pass the rule."""
    is_vip = df["vip"].fillna(False) if "vip" in df.columns else False

    in_country = df["country"].isin(countries)
    in_range = df["amount"].between(low, high)

    mask = in_country & (in_range | is_vip)
    return df.loc[mask, ["order_id", "country", "amount"]].copy()