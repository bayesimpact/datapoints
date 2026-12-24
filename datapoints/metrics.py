"""The few calculations used across editions."""

import pandas as pd


def percent(part, whole, digits: int = 0):
    """Share of `whole`, in %."""
    return (100 * part / whole).round(digits)


def share(table: pd.DataFrame, column: str, of: list[str]) -> pd.Series:
    """Weight of `column` among the columns `of`, row by row, in whole %."""
    return percent(table[column], table[of].sum(axis=1)).astype(int)


def specialisation(counts: pd.DataFrame, totals: pd.Series) -> pd.DataFrame:
    """Compare each place to the others, topic by topic.

    1 means the topic weighs as much here as elsewhere, 2 means twice as much.
    A missing count is a value too small to publish: its place is left out of
    the reference for that topic, so it does not pull the reference down.
    """
    reference = counts.sum() / counts.notna().mul(totals, axis=0).sum()
    return counts.div(totals, axis=0) / reference


def peaks(series: pd.DataFrame) -> pd.DataFrame:
    """For each column: when it peaks, how high, and how far above its median."""
    return pd.DataFrame({
        "peak": series.idxmax(),
        "value": series.max(),
        "median": series.median(),
        "ratio": (series.max() / series.median()).round(1),
    })
