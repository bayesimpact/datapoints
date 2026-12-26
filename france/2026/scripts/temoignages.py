"""Count the accounts of Services Publics + published from 1 January to 25 December 2026.

Read the public export line by line and keep totals only: no account is stored.
Run from the root with `uv run python france/2026/scripts/temoignages.py`.
"""

import csv
import re
from io import TextIOWrapper
from pathlib import Path
from urllib.request import urlopen

EXPORT = "https://static.data.gouv.fr/resources/liste-des-experiences-partagees-par-les-usagers/91ea5a74-35f9-48d3-86cb-4407bf766927/20261226-073635/export-experiences.csv"
START, END = "2026-01-01", "2026-12-26"  # END is left out
PERIOD = "janvier au 25 décembre 2026"
DATA = Path(__file__).resolve().parent.parent / "data"
FEELINGS = ["Positif", "Neutre", "Négatif"]
# Post is left out: too few accounts.
CHANNELS = {
    "Accueil": "À l’accueil", "Téléphone": "Au téléphone", "E-mail": "Par e-mail",
    "Démarche en ligne": "En ligne", "Compte ou espace personnel": "Dans son espace personnel",
}
EXPRESSIONS = ["impossible", "attente", "aucune réponse", "merci", "à l’écoute"]


def count(rows, fields):
    keys = [name for name in fields if name.startswith("Canaux Typologie")]
    patterns = {name: re.compile(rf"\b{name}\b") for name in EXPRESSIONS}
    months = {f"2026-{month:02}": [0] * 3 for month in range(1, 13)}
    channels = {name: [0] * 3 for name in CHANNELS.values()}
    contacts = {name: [0] * 3 for name in ["1", "2", "3", "4", "5 ou plus"]}
    expressions = {name: [0] * 3 for name in EXPRESSIONS}
    seen = set()
    for row in rows:
        day = row["Date de publication"]
        if not START <= day < END or row["ID expérience"] in seen:
            continue
        seen.add(row["ID expérience"])
        feeling = FEELINGS.index(row["Ressenti usager"])
        months[day[:7]][feeling] += 1
        used = {name.strip() for key in keys for name in row[key].split(",") if name.strip()}
        if used:
            contacts[list(contacts)[min(5, len(used)) - 1]][feeling] += 1
        if len(used) == 1 and (name := CHANNELS.get(*used)):
            channels[name][feeling] += 1
        text = f"{row['Titre']} {row['Description']}".lower().replace("'", "’")
        for name, pattern in patterns.items():
            expressions[name][feeling] += bool(pattern.search(text))
    return months, channels, contacts, expressions


def write(name, first, table, extra=()):
    with (DATA / f"{name}.csv").open("w", newline="") as file:
        out = csv.writer(file, lineterminator="\n")
        out.writerow([first, "positif", "neutre", "negatif"] + (["periode"] if extra else []))
        out.writerows([key, *values] + ([PERIOD] if extra else []) for key, values in table.items())
        out.writerows(extra)


if __name__ == "__main__":
    with urlopen(EXPORT, timeout=120) as raw:
        reader = csv.DictReader(TextIOWrapper(raw, encoding="utf-8-sig"), delimiter=";")
        months, channels, contacts, expressions = count(reader, reader.fieldnames)
    write("temoignages_par_mois", "mois", months)
    write("temoignages_par_canal", "canal", channels)
    write("temoignages_par_nombre_de_contacts", "contacts", contacts)
    # Outages come from the reading of the previous export, described in METHODE.md.
    outages = ["un site en panne", 28, 70, 1328, "décembre 2025 à novembre 2026"]
    write("temoignages_par_expression", "expression", expressions, [outages])
    print(sum(map(sum, months.values())), "accounts")
