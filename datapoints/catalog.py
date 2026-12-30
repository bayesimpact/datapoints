"""Normalize declared source metadata without inferring permission to redistribute."""

import argparse
import csv
import re
import unicodedata
from pathlib import Path

from .edition import ROOT, editions

FIELDS = ('source_id', 'country', 'edition_year', 'source_or_table', 'publisher', 'geography',
          'observation_period', 'unit', 'volume', 'license_as_declared', 'license_class',
          'original_url', 'source_file', 'review_status')
OPEN = {'Licence Ouverte 2.0', 'ODC-BY 1.0', 'Open Government Licence v3.0'}


def classify(declared: str) -> str:
    if declared in OPEN:
        return 'open-license-declared'
    if declared.startswith(('À confirmer', 'Aucune licence')):
        return 'unconfirmed'
    if declared.startswith(('Pas de licence ouverte', 'Totals only', 'Propre à chaque site')):
        return 'limited-or-no-open-license'
    return 'source-specific-terms'


def _slug(value: str) -> str:
    value = unicodedata.normalize('NFKD', value).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', value).strip('-')


def catalog(root: Path = ROOT):
    seen = set()
    for edition in editions(root):
        path = edition.path / 'data/sources.csv'
        with path.open(newline='', encoding='utf-8') as file:
            for row in csv.DictReader(file):
                # Legacy country formats are kept unchanged. Do not silently drop fields or
                # invent publisher/geography for sources that have not documented them.
                key = row.get('table') or row.get('source') or ''
                if not key:
                    raise ValueError(f'Source without label: {path}')
                ident = f'{edition.country}-{edition.year}-{_slug(key)}'
                if ident in seen:
                    raise ValueError(f'Duplicate source ID: {ident}')
                seen.add(ident)
                license = row.get('licence', '')
                yield dict(zip(FIELDS, (ident, edition.country, edition.year, key,
                    row.get('publisher', ''), row.get('area', ''), row.get('period', row.get('periode', '')),
                    row.get('unite', ''), row.get('volume', ''), license, classify(license),
                    row.get('link', row.get('lien', '')), row.get('file', ''), 'documentary-review-required')))


def write(path: Path, root: Path = ROOT) -> None:
    with path.open('w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(catalog(root))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'methodology/source-catalog.csv')
    write(parser.parse_args().output)


if __name__ == '__main__':
    main()
