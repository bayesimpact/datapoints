# Data Points

What do people look for when they need help? What do they go through, and what gets them unstuck?

[Data Points](https://www.bayesimpact.org/datapoints/france/2026) answers with data, one country and one year at a time. This repository holds what is behind the stories: the figures, the notebooks that recompute them, and the method.

*[Lire en français](README.fr.md)*

## Editions

| Country | Year | Page | Notebook | Data | Method |
|---|---|---|---|---|---|
| France | 2026 | [A year of solidarity](https://www.bayesimpact.org/datapoints/france/2026) | [notebook](france/2026/notebook.ipynb) | [CSV](france/2026/data) | [method](france/2026/METHODE.md) |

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

The definitions, the choices we made and what they leave out are in [ONTOLOGY.md](ONTOLOGY.md).

## Run it

You need [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/bayesimpact/datapoints.git
cd datapoints
uv run --with-requirements requirements.txt jupyter lab france/2026/notebook.ipynb
```

The notebook checks key figures shown on the page and stops if one of them no longer matches the data.

## What is in here

```
README.md, README.fr.md   why and how
ONTOLOGY.md               the shared vocabulary
<country>/<year>/
  notebook.ipynb          calculations and charts
  METHODE.md              where the data comes from, how to read it
  datapackage.json        every file and every column, described
  data/                   aggregates, as CSV
```

This repository contains totals only. No account, no message and no personal data.

## Add a country

1. Create `<country>/<year>/` with the same files.
2. List your sources in `data/sources.csv`, with volume, period and link.
3. Map each source's categories to the shared needs in `data/correspondances.csv`.
4. Publish aggregates only, and leave out small counts. France uses a minimum of 30.
5. Write down what the data cannot say.

A mistake, a better source, a country to suggest? [Open an issue](https://github.com/bayesimpact/datapoints/issues).

## License

The code, the notebooks and the ontology are under the [MIT license](LICENSE). The figures in `data/` come from the sources listed in each edition's `sources.csv` and stay under the terms of those sources.
