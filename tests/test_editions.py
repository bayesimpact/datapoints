"""What every edition must respect, whatever the country."""

import csv
import json

import pytest

from datapoints import ontology
from datapoints.edition import editions

ALL = pytest.mark.parametrize("edition", editions(), ids=repr)


@ALL
def test_every_file_is_described(edition):
    package = json.loads((edition.path / "datapackage.json").read_text())
    described = {r["path"]: [f["name"] for f in r["schema"]["fields"]] for r in package["resources"]}
    found = {}
    for path in (edition.path / "data").glob("*.csv"):
        with path.open(newline="") as file:
            found[f"data/{path.name}"] = next(csv.reader(file))
    assert found == described


@ALL
def test_every_source_states_its_licence(edition):
    assert edition.load("sources").licence.notna().all()


@ALL
def test_needs_exist_in_the_ontology(edition):
    used = set(edition.load("mapping").need.dropna())
    assert used <= set(ontology.needs().index)


@ALL
def test_has_method_and_notebooks(edition):
    assert (edition.path / "METHODE.md").exists() or (edition.path / "METHOD.md").exists()
    assert list((edition.path / "notebooks").glob("*.ipynb"))
