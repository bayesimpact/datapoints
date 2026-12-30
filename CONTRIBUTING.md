# Contributing to Data Points

We welcome corrections, new sources, notebooks and new country editions.

Start with [the common methodology](methodology/README.md), [source rights](methodology/SOURCES.md) and [ontology](ontology/README.md). For an existing edition, read its method and source register and keep the original labels and data units.

To prepare a new country/year:

```bash
uv run --locked python -m datapoints.scaffold kenya 2027 --language en
```

This creates a **draft** skeleton only, with no fabricated data or source claims. Fill the source and claim registers, add authorised aggregate tables and describe them in `datapackage.json`, add notebooks/scripts and tests. Until the edition is ready, do not list it on the public landing page. Use local language for the method; the template is available in English and French.

A pull request should specify the sources, exact definitions and calculations, changed claims, what can be reproduced, rights or privacy limits, and test results. No raw personal or confidential data. Contact the maintainers through an issue for a proposed source or correction; keep private materials out of public issues.
