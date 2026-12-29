# Data Points

What do people look for when they need help? What do they go through, and what gets them unstuck?

[Data Points](https://www.bayesimpact.org/datapoints) answers with data, one country and one year at a time. This repository holds what is behind the stories: the figures, the notebooks that recompute them, and the method.

*[Lire en français](README.fr.md)*

## Editions

| Country | Year | Page | Notebooks | Data | Method |
|---|---|---|---|---|---|
| [France](france) | [2026](france/2026) | [A year of solidarity](https://www.bayesimpact.org/datapoints/france/2026) | [notebooks](france/2026/notebooks) | [CSV](france/2026/data) | [method](france/2026/METHODE.md) |
| [United Kingdom](uk) | [2026](uk/2026) | [A year of waiting](https://www.bayesimpact.org/datapoints/uk/2026) | [notebooks](uk/2026/notebooks) | [CSV](uk/2026/data) | [method](uk/2026/METHOD.md) |

France comes first. The structure is made for other countries to join.

## Why we do this

[Bayes Impact](https://www.bayesimpact.org) is a technology nonprofit. We put AI to work for people in need and those who help them, with governments and frontline organizations.

A question like "where can I eat tonight?" or "why did my benefits stop?" tells you something no org chart does. It says what people need, in their own words, at the moment they need it.

These signals exist, scattered across directories, public feedback platforms, help groups and surveys. They are rarely read together. We think they should be, because AI that helps people has to start there. It takes:

1. **Knowing what people actually ask.** Their questions rarely use the words of the administration.
2. **Knowing where things get stuck.** A clear answer is of little use when the file itself is blocked.
3. **Knowing when a person is needed.** Often, what helps is someone at a desk, on the phone or in a local association.
4. **Being open to checking.** Figures about people's lives should come with their source, their calculation and their limits.

## One need, many categories

A person loses their job. For them, it is one situation. For the services around them, it is a registration, a benefit claim, a housing file and a health cover, each with its own vocabulary.

Every source has its own categories too. To read them together, we need a shared, simple vocabulary: a small ontology. Ours starts from the **need** and links to it what people search for, what they report, and what helped.

```mermaid
flowchart LR
  P([A person]) -->|has| B[Need]
  B -->|shows up in| S[Signal<br/>search, account, message, survey answer]
  S -->|goes through| C[Channel]
  S -->|describes| O[Obstacle]
  O -->|eased by| A[Help]
  A -->|leads to| I[Outcome]
```

The definitions, the choices we made and what they leave out are in [ontology](ontology/README.md).

## How it is organized

What is shared sits at the top. What belongs to a country stays in its folder, then one folder per year, because sources differ from one country to the next.

```
datapoints/            the library, the same for every country
  edition.py           open an edition, read its tables, save its views
  metrics.py           shares, peaks, regional index
  ontology.py          link a source's categories to the shared needs
  views.py             the charts
ontology/              the shared vocabulary and the list of needs
france/                one folder per country: its sources and how they work
  2026/                one folder per year
    data/              aggregates, as CSV
    notebooks/         one question per notebook
    views/             the charts they produce, as SVG
    scripts/           the counts redone from a public export
    METHODE.md         where the data comes from, how to read it
    datapackage.json   every file and every column, described
tests/                 the calculations, and the key figures shown on the page
```

This repository contains totals, and one table with one row per public web page, without its site, address or town. No account, no message and no personal data.

## Run it

You need [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/bayesimpact/datapoints.git
cd datapoints
uv run jupyter lab france/2026/notebooks
```

Or straight from Python:

```python
from datapoints import Edition, metrics

france = Edition("france", 2026)
france.tables                                   # what is available
empty = france.load("recherches_sans_adresse", "recherche")
metrics.percent(empty.sans_resultat, empty.total)
```

`uv run pytest` checks the library, the structure of each edition and key figures shown on the page.

## Add a country or a year

1. Create `<country>/<year>/` with the same folders. Use the country’s language for the text and for country-specific Markdown filenames. For example, France uses `METHODE.md` and `A_SAVOIR.md`, the UK uses `METHOD.md` and `GOOD_TO_KNOW.md`. Keep `README.md` as the entry point.
2. List the sources in `data/sources.csv`, with volume, period, licence and link. Read the licence on the site of the source. If you find none, say so.
3. Link each source's categories to the shared needs in `data/mapping.csv`.
4. Describe every table in `datapackage.json`. The tests compare it with the files.
5. Publish aggregates only, and leave out small counts. France uses a minimum of 30 for regions.
6. Write down what the data cannot say.

A mistake, a better source, a country to suggest? [Open an issue](https://github.com/bayesimpact/datapoints/issues).

## License

The code, the notebooks and the ontology are under the [MIT license](LICENSE). The figures in `data/` come from the sources listed in each edition's `sources.csv` and stay under the terms of those sources. The `licence` column gives them for each source. The Démarche Numérique figures derive from its open catalogue, under the [ODC-BY](https://opendatacommons.org/licenses/by/1-0/) license, and its public statistics.
