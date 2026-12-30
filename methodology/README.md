# Shared methodology

Data Points is an annual series of evidence-led stories, from the perspective of people who need help. It is not a representative survey of a country unless the specific source is one. Countries may use different sources and metrics; we do not force a global ranking.

## Common framework

1. Start with a need, the signal it leaves, the channel, the obstacle, the help and the outcome. Use the [shared ontology](../ontology/README.md) while preserving the original category and its local meaning.
2. Describe the observation before calculating: an event, search, account, claim, case, household, person, municipality or answer. State the denominator, geography, observation period and publication or retrieval date. One search is not one person, and an edition's year is not necessarily the year of every source.
3. Compare like with like. Use matching time windows and scopes; identify shifts in source coverage, definitions, reporting completeness and filtering. Distinguish absolute counts, shares, indices, and relative changes. Never add unlike units or claim causation from a correlation.
4. Distinguish evidence levels: official or partner data, reports, traces of use, qualitative accounts, and model-assisted classification. State unknowns, selection bias, missing values, suppression, uncertainty, revisions and validation, including human review where applicable. Use model output as a measurement instrument, not as ground truth.
5. Each published claim should point to a source ID, exact aggregate or report page, formula or calculation, unit and limits. A source may be public without its underlying data being redistributable. See [source rights](SOURCES.md).

[Two worked claim examples](claim-examples.csv) show how the fields distinguish the selected French accounts from all cases, and the English plans issued from those measured for delays. These are examples, not a complete register or new statistical releases.

## Reproduction levels

- **Full**: authorised inputs and the documented pipeline can recreate the aggregate and claim.
- **From aggregates**: public tables recreate the calculation, but raw inputs or the upstream collection are not redistributable or not available.
- **Published statistic**: an external published figure is cited with its definition, geography, date and page; no implied independent reconstruction.
- **Not reproducible**: a source or a step is missing; mark it and resolve or omit the claim before publication.

Run the code with the pinned lockfile. Use `uv run --locked pytest` for common invariants and country-specific checks. Notebooks reproduce views from each edition's committed tables. Where source downloads are authorised, record their exact release, retrieval date, checksum and reproducible transformation. A future corrected edition should record what changed rather than silently overwrite the meaning of a figure.

## Repository structure

```text
methodology/             common research and source-rights rules
ontology/                shared vocabulary and mappings
datapoints/             shared code, metrics and scaffold
<country>/              country-specific source landscape
   <year>/               edition README, method, data and notebooks
     edition.json        edition metadata and status (new editions)
     source-register.csv source-level provenance and rights (new editions)
     claims.csv          claim-level evidence and denominators (new editions)
     data/               authorised aggregates, with datapackage.json at edition root
     scripts/            reproducible transformations and source adapters
     notebooks/          analysis and interpretation
     views/              generated figures
tests/                  common and edition-specific checks
```

The existing France and UK editions retain their current layouts, source tables and notebooks. Migrate their registers incrementally without changing historical data or URLs. A new draft is not an edition in the public index until its evidence is ready and reviewed.
