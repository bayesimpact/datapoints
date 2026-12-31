# France 2026: claim evidence register (incremental)

[Claims CSV](claims.csv) · [Existing source catalogue](../../methodology/source-catalog.csv) · [Edition method](METHODE.md)

The register inventories selected claims already made in the France edition. It is not a new release, a complete audit, or publication/rights approval. One row represents one claim; `source_ids` and `evidence_path_or_url` use `|` to separate existing references. The `numerator` and `denominator` fields are numeric evidence, not a reconstruction of weighted or rounded estimates. For external percentages, the formula gives the reported value, a denominator where the report explicitly provides one, and leaves an unknown exact numerator empty. For a count, a denominator is not needed. `source-checked` means the cited report supports the stated statistic, not that redistribution rights or underlying microdata were verified. `aggregate-checked` means the committed tables recreate the arithmetic, not their upstream pipeline. Review statuses can still require rights or documentary review.

## Reproducing the current aggregate calculations

The underlying published aggregate tables and code are pinned to repository commit [`3d5a389eff372174eb0a72ead387abd5f8c37102`](https://github.com/bayesimpact/datapoints/tree/3d5a389eff372174eb0a72ead387abd5f8c37102/france/2026). `data/sources.csv` and `data/recherches_robot_noel.csv` changed on 31 December 2026, when `data/recherches_decompte.csv` was added: their IDs below are the current ones. Git blob IDs below identify exact *committed* files, not downloaded original datasets or independent upstream checksums.

| Evidence | Git blob SHA-1 |
| --- | --- |
| [data/sources.csv](data/sources.csv) | `4ac6b13f786cf66fc5b48bced4d722b48990d845` |
| [data/recherches_decompte.csv](data/recherches_decompte.csv) | `fd4699912119a3214f3e7f0e625a48589597a5a4` |
| [data/recherches_robot_noel.csv](data/recherches_robot_noel.csv) | `c13d428f505b236a15706b11daaec783191705a4` |
| [data/temoignages_par_mois.csv](data/temoignages_par_mois.csv) | `08d6a51703f23dd3399c1b95e4cdb280a4fe0697` |
| [data/deblocages.csv](data/deblocages.csv) | `ba9eef93c7d808cb2ace514cae00dcc43a2be99d` |
| [data/defenseur_des_droits.csv](data/defenseur_des_droits.csv) | `b5ae910409ec7c03c9f470695fa2c6b7b90a814a` |
| [scripts/temoignages.py](scripts/temoignages.py) | `e2fcd63998308114bd5ff43e3e3a871ecee2cf75` |

Run `uv run --locked pytest tests/test_france_claims.py tests/test_france_2026.py` from the repository root. Tests check catalogue references, the existing cover totals, DDD denominator rows and the exact 180/309 grouping. The external reports are documentary evidence, not independently replicated surveys.

- **Services Publics +:** [official DITP dataset](https://www.data.gouv.fr/datasets/liste-des-experiences-partagees-par-les-usagers) declares Licence Ouverte 2.0. The stable resource resolver `https://www.data.gouv.fr/api/1/datasets/r/91ea5a74-35f9-48d3-86cb-4407bf766927` serves the latest export, not an immutable version. The current `scripts/temoignages.py` uses published date, an exclusive end date of 26 December 2026, deduplicates experience IDs, and writes aggregate counts. Use an authorised, locally retained dated export as the script argument to re-run it. For a future reproducible release, record the export resource ID, exact retrieval timestamp, release metadata and SHA-256 of the bytes before processing; record script commit, environment/lockfile and generated output checksums. No exact historical export checksum or identical source re-run is established in this register; the public export can change. Do not commit raw free text or row-level records.
- **Selected accounts that advanced:** the separate 309-account classification is not reconstructed by the above count script. The aggregate supports 180/309; the method describes model-assisted selection and one main motive. Record separate edition/release metadata and approved classification specification when available without publishing row-level material.
- **Soliguide:** the count was corrected on 31 December 2026: a search writes two lines in the log and is now counted once. `data/recherches_decompte.csv` gives every step from the raw log to the searches kept. Current public tables support the subtraction; the underlying partner capture and exact filter execution cannot be independently rerun from this repository. Terms remain unconfirmed; only existing aggregate evidence is referenced.
- **Survey totals:** sampled questionnaires can overlap in real people. The total is a sum of sample sizes, not a pooled representative measure. The 61%, 23%, 72% estimates have different denominators. No population counts are inferred from the rounded percentages.
- **DREES and Insee:** cite their original report/edition. The RSA range is based on two estimates for 2021 Q4; the Insee visual represents approximate shares in distinct municipality categories, not individual municipalities or absolute counts. The latter report offers a spreadsheet; the particular table/category counts and spreadsheet version or checksum have not been independently pinned here.

## Gaps, not claims cleared for reuse

Google Trends appears in the edition as relative changes for French search terms over matched January–November windows; [data/google_trends.csv](data/google_trends.csv) gives yearly means for 49 terms, read term by term on 30 December 2026. The monthly series are not published and no independently verified public snapshot is present. No register claim or invented source ID is issued for those figures yet. For a later review, record the query terms (not topics unless indicated), geography, search type, category, dates, export timestamp and checksum, the normalization method and nonzero reference series, and the change formula; publish only evidence for which rights are clear. A generic [Google Trends](https://trends.google.com/trends/) homepage does not reproduce a historical result. Cross-source comparisons require the independently verified local denominator and the matching period; do not compare absolute levels of independently normalized series.

The cover counts the accounts published on Services Publics + alone. The totals from online support groups were withdrawn on 30 December 2026. No private source, group-level content, identifiers, or raw data are added.
