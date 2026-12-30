# Sources, rights and attribution

Open code is not an assertion that every dataset behind the research is open. Each source register records the actual publisher, original link, release or observation period, date accessed, unit, geographic coverage and source-specific licence or rights status.

## Source classes

- **Open licensed**: cite the exact licence and attribution requirements; keep authorised snapshots or reproducible download and transform scripts with version and checksum. Do not copy data that the licence excludes, or expose personal information.
- **Partner or permissioned**: record the scope of the agreement and permitted outputs. Publish only what the permission covers, typically approved aggregates; keep raw data outside this repository.
- **Publicly available, not open licensed**: link to the original and cite specific published figures where appropriate. Public visibility alone does not grant redistribution rights.
- **Unconfirmed**: record what is missing and do not assume public redistribution is permitted. Resolve permissions and privacy review before release. If a source is already used and its rights remain unconfirmed, review it and its derived outputs before the next release.

Civic Ontology can be recorded as the collection or structuring pipeline where it was actually used, alongside the original publisher, source URL, date and method. We plan to publish our large-scale public-information collection infrastructure as part of [Civic Ontology](https://www.bayesimpact.org/research/#civic-ontology), to improve reproducibility of permitted public-data collection. This does not replace source attribution or confer a licence. The same applies to Bayes Platform telemetry and partner data. We do not present other organisations' datasets as our own.

## Data protection and small cells

Only export the authorised aggregates necessary to support claims. Never commit raw personal accounts, messages, credentials, personal identifiers or confidential inputs. Aggregation and pseudonymisation alone do not automatically eliminate privacy risk or other rights obligations. Apply a risk-based suppression threshold, document the choice and examine cross-table disclosure. For model-assisted analysis, document selection, classification criteria, validation, model/version and handling of sensitive content; keep restricted inputs in controlled systems.

## Registers for new editions

The scaffold provides `source-register.csv` and `claims.csv`. The edition's `data/sources.csv` or equivalent original source table can be retained; the common register connects it to a stable source ID and explicit rights decisions. A claim may have several sources, but must keep their populations and units distinct.

Before publication: check upstream terms, attribution and permissions; assess disclosure risk; mark reproduction level; verify every claim's denominator, time and geography; regenerate the relevant tests and views. A missing decision is a review blocker, not a licence.

## Existing France and UK source inventory

[The common catalogue](source-catalog.csv) is generated from the existing two edition manifests. Its licence classes report what the local source tables **declare**, not independent legal clearance. Unknown fields remain blank and each entry still requires review. Regenerate it with `uv run --locked python -m datapoints.catalog`. For each openly licensed source, the next step is to pin its version or immutable download URL, checksum and transformation; do not make a new copy merely because it is visible online.
