import csv
import json

import pytest

from datapoints.edition import editions
from datapoints.scaffold import CLAIM_FIELDS, SOURCE_FIELDS, scaffold


def test_scaffold_is_a_draft_not_a_published_edition(tmp_path):
    path = scaffold('kenya', 2027, root=tmp_path)
    assert json.loads((path / 'edition.json').read_text())['status'] == 'draft'
    assert (path / 'METHOD.md').exists()
    for name, fields in [('source-register.csv', SOURCE_FIELDS), ('claims.csv', CLAIM_FIELDS)]:
        with (path / name).open(newline='', encoding='utf-8') as file:
            assert list(csv.reader(file)) == [list(fields)]
    assert not editions(tmp_path)
    with pytest.raises(FileExistsError):
        scaffold('kenya', 2027, root=tmp_path)


def test_french_and_invalid_slug(tmp_path):
    assert (scaffold('senegal', 2027, 'fr', tmp_path) / 'METHODE.md').exists()
    with pytest.raises(ValueError):
        scaffold('../other', 2027, root=tmp_path)


def test_catalog_preserves_declared_licences():
    from datapoints.catalog import catalog, classify
    entries = list(catalog())
    assert {e['country'] for e in entries} >= {'france', 'uk'}
    assert len(entries) == len({e['source_id'] for e in entries})
    assert all(e['license_as_declared'] and e['review_status'] == 'documentary-review-required' for e in entries)
    assert classify('Licence Ouverte 2.0') == 'open-license-declared'
    assert classify('À confirmer avec Solinum') == 'unconfirmed'
    assert classify('Pas de licence ouverte, seuls des totaux sont publiés') == 'limited-or-no-open-license'


def test_claim_examples_link_to_the_catalog_and_evidence():
    from datapoints.catalog import catalog
    from datapoints.edition import ROOT
    ids = {e['source_id'] for e in catalog()}
    with (ROOT / 'methodology' / 'claim-examples.csv').open(newline='', encoding='utf-8') as file:
        for row in csv.DictReader(file):
            assert set(row['source_ids'].split('|')) <= ids
            assert (ROOT / row['evidence_path_or_url']).is_file()
            assert row['denominator'] or row['measure'] == 'count'
