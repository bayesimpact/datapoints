# Data Points

[Bayes Impact](https://www.bayesimpact.org) is a technology nonprofit building AI for people who need help and the people who help them. [Bayes Platform](https://www.bayesimpact.org/platform/) enables public institutions and nonprofits to build AI grounded in their knowledge and services. Through [Civic Ontology](https://www.bayesimpact.org/research/#civic-ontology), we are researching how to make public information understandable and usable by AI.

[Data Points](https://www.bayesimpact.org/datapoints) is about telling stories as seen from the perspective of those who need help. Because each data point is a human story.

What are people looking for? Where do they get stuck? What helps them move forward?

We bring together signals from the field, public data and research, one country and one year at a time. We share the figures, code, sources and limitations so that others can check them, build on them and tell their own stories. We plan to open-source our large-scale public-information collection infrastructure as part of [Civic Ontology](https://www.bayesimpact.org/research/#civic-ontology).

## Editions

| Country | Year | Read | Explore |
|---|---|---|---|
| France | 2026 | [A year of solidarity](https://www.bayesimpact.org/datapoints/france/2026) | [Data · notebooks · method](france/2026) |
| United Kingdom | 2026 | [A year of waiting](https://www.bayesimpact.org/datapoints/uk/2026) | [Data · notebooks · method](uk/2026) |

## Research in the open

- [Shared methodology](methodology/README.md) and [ontology](ontology/README.md)
- [Source catalogue](methodology/source-catalog.csv) and [rights and attribution](methodology/SOURCES.md)
- [Contribute an edition or a correction](CONTRIBUTING.md)

```bash
git clone https://github.com/bayesimpact/datapoints.git
cd datapoints
uv run --locked pytest
uv run --locked jupyter lab
```

Code and notebooks are [MIT licensed](LICENSE). Data retain their source-specific terms; see the edition source registers. Not every underlying dataset can be redistributed or independently reconstructed.

*[Lire en français](README.fr.md)*
