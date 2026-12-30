"""Create a draft country/year edition without publishing data or indexing it."""

import argparse
import csv
import json
import re
from pathlib import Path

from .edition import ROOT

SOURCE_FIELDS = (
    'source_id', 'title', 'publisher', 'original_url', 'license', 'rights_status',
    'access', 'collection_pipeline', 'observation_start', 'observation_end',
    'published_at', 'retrieved_at', 'unit', 'geography', 'reproduction_level',
    'snapshot_or_checksum', 'limitations',
)
CLAIM_FIELDS = (
    'claim_id', 'source_ids', 'headline', 'measure', 'numerator', 'denominator',
    'unit', 'geography', 'period', 'evidence_path_or_url', 'selector_or_page',
    'formula', 'reproduction_level', 'review_status', 'limitations',
)


def _csv_header(path: Path, fields: tuple[str, ...]) -> None:
    with path.open('w', newline='', encoding='utf-8') as file:
        csv.writer(file).writerow(fields)


def scaffold(country: str, year: int, language: str = 'en', root: Path = ROOT) -> Path:
    if not re.fullmatch(r'[a-z][a-z0-9]*(?:-[a-z0-9]+)*', country):
        raise ValueError('country must be a lowercase slug, e.g. kenya')
    if not isinstance(year, int) or not 1900 <= year <= 9999:
        raise ValueError('year must be four digits')
    if language not in {'en', 'fr'}:
        raise ValueError('language must be en or fr')
    path = Path(root) / country / str(year)
    path.mkdir(parents=True, exist_ok=False)
    for subdir in ('data', 'scripts', 'notebooks', 'views'):
        (path / subdir).mkdir()
        (path / subdir / '.gitkeep').write_text('', encoding='utf-8')
    (path / 'edition.json').write_text(json.dumps({
        'country': country, 'year': year, 'language': language,
        'status': 'draft', 'register_version': 1,
    }, indent=2) + '\n', encoding='utf-8')
    _csv_header(path / 'source-register.csv', SOURCE_FIELDS)
    _csv_header(path / 'claims.csv', CLAIM_FIELDS)
    _csv_header(path / 'data/mapping.csv', ('source', 'category', 'need'))
    method = 'METHODE.md' if language == 'fr' else 'METHOD.md'
    readme = (f'# {country.title()} — {year}\n\nÉbauche : aucune donnée ni affirmation publiée.\n\n' if language == 'fr' else
              f'# {country.title()} — {year}\n\nDraft: no published data or claims.\n\n')
    (path / 'README.md').write_text(readme + f'[Method / Méthode]({method}) · [Sources](source-register.csv) · [Claims](claims.csv)\n', encoding='utf-8')
    headings = ('Question de recherche', 'Sources et droits', 'Population, unités et période', 'Calculs et validation', 'Limites et incertitudes', 'Reproduction') if language == 'fr' else ('Research question', 'Sources and rights', 'Population, units and period', 'Calculations and validation', 'Limits and uncertainty', 'Reproduction')
    (path / method).write_text('# ' + ('Méthode' if language == 'fr' else 'Method') + '\n\n' + '\n\n'.join('## ' + h for h in headings) + '\n', encoding='utf-8')
    # No datapackage.json until data and schemas are actually prepared: the existing
    # editions() index will not mistake an empty draft for a published edition.
    return path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('country')
    parser.add_argument('year', type=int)
    parser.add_argument('--language', choices=['en', 'fr'], default='en')
    args = parser.parse_args()
    print(scaffold(args.country, args.year, args.language))


if __name__ == '__main__':
    main()
