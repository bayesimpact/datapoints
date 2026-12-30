"""Check claim-register arithmetic against public, committed aggregate evidence.

No network, raw records or private source data are required.
"""
import csv
from pathlib import Path

from datapoints.scaffold import CLAIM_FIELDS

ROOT = Path(__file__).resolve().parents[1]
EDITION = ROOT / "france" / "2026"
PREFIX = "france-2026-"


def rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def claims():
    return {r["claim_id"]: r for r in rows(EDITION / "claims.csv")}


def test_france_claim_register_references():
    with (EDITION / "claims.csv").open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        assert tuple(reader.fieldnames) == CLAIM_FIELDS
        entries = list(reader)
    assert len(entries) == len({r["claim_id"] for r in entries})
    catalogue = {r["source_id"] for r in rows(ROOT / "methodology" / "source-catalog.csv")}
    for r in entries:
        assert r["claim_id"].startswith(PREFIX)
        assert set(r["source_ids"].split("|")) <= catalogue
        assert r["period"] and r["unit"] and r["formula"] and r["limitations"]
        assert r["reproduction_level"] in {"from-aggregates", "published-statistic"}
        for path in r["evidence_path_or_url"].split("|"):
            if not path.startswith("https://"):
                assert (ROOT / path).is_file()
        if r["measure"] == "share" and r["numerator"]:
            assert 0 < int(r["numerator"]) <= int(r["denominator"])


def test_france_cover_registry_counts():
    c = claims()
    volumes = {r["source"]: r["volume"] for r in rows(EDITION / "data/sources.csv")}
    robot = sum(int(r["recherches_du_robot"]) for r in rows(EDITION / "data/recherches_robot_noel.csv"))
    assert robot == 1310351
    all_searches = int(volumes["Soliguide, avec Solinum, toutes les recherches lues"])
    filtered = int(volumes["Soliguide, avec Solinum, sans les recherches automatisées"])
    assert int(c[PREFIX + "soliguide-searches"]["numerator"]) == all_searches - robot == filtered == 4049683
    assert c[PREFIX + "soliguide-searches"]["review_status"] == "rights-review-required"
    accounts = sum(int(r[k]) for r in rows(EDITION / "data/temoignages_par_mois.csv")
                   for k in ("positif", "neutre", "negatif"))
    assert int(c[PREFIX + "services-publics-accounts"]["numerator"]) == accounts == int(volumes["Services Publics +"]) == 39629
    group_total = int(volumes["Groupes d’entraide en ligne, le 24 décembre 2026"])
    assert accounts + group_total == int(c[PREFIX + "cover-accounts-and-messages"]["numerator"]) == 48113
    assert c[PREFIX + "cover-accounts-and-messages"]["review_status"] == "rights-review-required"
    surveys = ("Défenseur des droits, Accès aux droits 2024", "Défenseur des droits, Accès aux droits 2016",
               "Crédoc, Baromètre du numérique 2025", "Institut Paul Delouvrier et DITP, baromètre 2024")
    assert sum(int(volumes[k]) for k in surveys) == int(c[PREFIX + "cover-survey-samples"]["numerator"]) == 16838


def test_france_registry_keeps_denominators_distinct():
    c = claims()
    outcomes = rows(EDITION / "data/deblocages.csv")
    helped = sum(int(r["recits"]) for r in outcomes if r["issue"] in {"réponse du service public", "coup de main"})
    total = sum(int(r["recits"]) for r in outcomes)
    claim = c[PREFIX + "what-helped"]
    assert helped == int(claim["numerator"]) == 180
    assert total == int(claim["denominator"]) == 309
    assert "selected" in claim["unit"]
    ddd = rows(EDITION / "data/defenseur_des_droits.csv")
    for year, no_difficulty, answered, contact, subgroup in (("2016", 61, 5091, 38, 2887), ("2024", 39, 5021, 72, 2182)):
        difficulty_row = next(r for r in ddd if r["annee"] == year and r["reponse"].startswith("Jamais"))
        contact_row = next(r for r in ddd if r["annee"] == year and r["reponse"].startswith("Du mal"))
        assert int(difficulty_row["pourcent"]) == no_difficulty
        assert int(contact_row["pourcent"]) == contact
        assert int(c[PREFIX + "difficulty-" + year]["denominator"]) == int(difficulty_row["personnes_interrogees"]) == answered
        assert int(c[PREFIX + "contact-" + year]["denominator"]) == int(contact_row["personnes_interrogees"]) == subgroup
        assert c[PREFIX + "difficulty-" + year]["numerator"] == c[PREFIX + "contact-" + year]["numerator"] == ""
    assert c[PREFIX + "gave-up-right"]["denominator"] == ""
    assert c[PREFIX + "rsa-non-takeup"]["period"].startswith("2021 Q4")
    assert c[PREFIX + "equipment-urban"]["denominator"] == c[PREFIX + "equipment-rural"]["denominator"] == ""
