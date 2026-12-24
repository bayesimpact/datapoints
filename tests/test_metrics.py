import pandas as pd
import pytest

from datapoints import metrics


def test_share():
    table = pd.DataFrame({"yes": [3, 0], "no": [1, 5]})
    assert list(metrics.share(table, "yes", of=["yes", "no"])) == [75, 0]


def test_specialisation_is_one_when_places_are_alike():
    counts = pd.DataFrame({"food": [10, 20]}, index=["a", "b"])
    result = metrics.specialisation(counts, pd.Series({"a": 100, "b": 200}))
    assert list(result.food) == pytest.approx([1, 1])


def test_specialisation_ignores_hidden_small_counts():
    counts = pd.DataFrame({"food": [10, None]}, index=["a", "b"])
    result = metrics.specialisation(counts, pd.Series({"a": 100, "b": 900}))
    assert result.food["a"] == pytest.approx(1)
    assert pd.isna(result.food["b"])
