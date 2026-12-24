"""Link the categories of each source to the shared needs of `ontology/needs.csv`."""

import pandas as pd

from datapoints.edition import ROOT


def needs(language: str = "en") -> pd.Series:
    """Names of the needs, by code."""
    return pd.read_csv(ROOT / "ontology" / "needs.csv", index_col="code")[language]


def by_need(counts, mapping: pd.DataFrame, source: str, language: str = "en"):
    """Add up the categories of one source, need by need.

    Categories without a need are left out. Sources are never mixed: a search
    and an account do not have the same unit.
    """
    links = mapping[mapping.source == source].dropna(subset="need")
    names = links.set_index("category").need.map(needs(language)).rename(None)
    return counts.groupby(names).sum()
