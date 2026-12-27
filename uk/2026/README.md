# A year of waiting, United Kingdom 2026

[Read the page](https://www.bayesimpact.org/datapoints/uk/2026) · [Method](METHOD.md) · [Good to know](GOOD_TO_KNOW.md) · [Data](data)

## The notebooks

1. [A home](notebooks/1-a-home.ipynb)
2. [The wait](notebooks/2-the-wait.ipynb)
3. [On hold](notebooks/3-on-hold.ipynb)
4. [The small print](notebooks/4-the-small-print.ipynb)
5. [Unclaimed](notebooks/5-unclaimed.ipynb)
6. [What people say](notebooks/6-what-people-say.ipynb)
7. [Complaints, and what a second look changes](notebooks/7-complaints.ipynb)

## A few views

![Children in temporary accommodation in England](views/children.svg)

![Median weeks for a new Personal Independence Payment claim](views/pip.svg)

![Answered calls that had waited more than ten minutes](views/phone.svg)

![Appeals decided in favour of the person](views/appeals.svg)

![Benefit appeals waiting](views/appeals-waiting.svg)

![Education, health and care plans issued within 20 weeks](views/plans.svg)

## Rebuild the tables

```bash
uv run python uk/2026/scripts/fetch.py     # download the official files, slowly
uv run python uk/2026/scripts/tables.py    # rebuild data/ and datapackage.json
```

Three files are downloaded by hand, because their websites are closed to robots. Two come from [the ombudsman's data page](https://www.lgo.org.uk/information-centre/our-data). The third is the England-level time series, on [NHS England's page](https://www.england.nhs.uk/statistics/statistical-work-areas/rtt-waiting-times/rtt-data-2026-27/). `fetch.py` says which.
