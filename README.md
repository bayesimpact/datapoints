# Data Points

![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)

[Data Points](https://www.bayesimpact.org/datapoints) is about telling stories as seen from the perspective of those who need help. **Because each data point is a human story.**

What are people looking for? Where do they get stuck? What helps them move forward?

## About Bayes Impact

[Bayes Impact](https://www.bayesimpact.org) is a technology nonprofit building AI for people who need help and the people who help them. [Bayes Platform](https://www.bayesimpact.org/platform/) enables public institutions and nonprofits to build AI grounded in their knowledge and services.

## What Data Points does

- **Stories from the field:** bring together traces of use, public data and research.
- **Country editions:** explore local needs, obstacles and outcomes, one country and one year at a time.
- **Open research:** share figures, code, sources and limitations so others can check them, build on them and tell their own stories.

## Editions

| Country | Year | Read | Explore |
|---|---|---|---|
| France | 2026 | [A year of solidarity](https://www.bayesimpact.org/datapoints/france/2026) | [Data · notebooks · method](france/2026) |
| United Kingdom | 2026 | [A year of waiting](https://www.bayesimpact.org/datapoints/uk/2026) | [Data · notebooks · method](uk/2026) |

## Methodology and sources

Through [Civic Ontology](https://www.bayesimpact.org/research/#civic-ontology), we are researching how to make public information understandable and usable by AI. [The toolkit and examples on GitHub](https://github.com/bayesimpact/civic-ontology-toolkit) show how to trace each fact to its source and flag what needs review when the source changes.

- [Shared methodology](methodology/README.md) and [ontology](ontology/README.md)
- [Source catalogue](methodology/source-catalog.csv) and [rights and attribution](methodology/SOURCES.md)
- [France 2026 claim-level evidence](france/2026/EVIDENCE.md)

## Getting started

Install Python 3.11+ and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/bayesimpact/datapoints.git
cd datapoints
uv sync --locked
uv run --locked pytest
uv run --locked jupyter lab
```

## Project structure

```text
methodology/    Common method and source catalogue
ontology/       Shared vocabulary and mappings
datapoints/     Shared code and edition scaffold
france/2026/    French edition
uk/2026/        UK edition
tests/         Reproducibility checks
```

New editions follow the same country/year structure. See the [common framework](methodology/README.md).

## Contributing

We welcome corrections, new sources, notebooks and new country editions. See [Contributing](CONTRIBUTING.md) to start.

## License

Code and notebooks are [MIT licensed](LICENSE). Data retain their source-specific terms; see the edition source registers. Not every underlying dataset can be redistributed or independently reconstructed.

## Citing & credit

Data Points is developed and published by Bayes Impact. Cite the relevant edition and its underlying sources when reusing our work. See [CITATION.cff](CITATION.cff).

Development and research workflows have been assisted by AI tools, including Claude and Codex. Bayes Impact is responsible for the published work. The Git history records individual contributions.

*[Lire en français](README.fr.md)*
