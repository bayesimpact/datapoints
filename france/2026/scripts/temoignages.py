"""Count the accounts of Services Publics + published from 1 January to 25 December 2026.

Read the public export line by line and keep totals only: no account is stored.
Run from the root with `uv run python france/2026/scripts/temoignages.py`, or add the path of an export already on disk.
"""

import csv
import re
import sys
from datetime import date, timedelta
from html import unescape
from io import TextIOWrapper
from pathlib import Path
from urllib.request import urlopen

# The address that always leads to the latest export. A dated address stops working the next day.
EXPORT = "https://www.data.gouv.fr/api/1/datasets/r/91ea5a74-35f9-48d3-86cb-4407bf766927"
START, END = "2026-01-01", "2026-12-26"  # END is left out
# The weekly table goes back one year more, to compare the same week. It follows the day an account was written.
FIRST_WEEK = date(2024, 12, 30)
WEEKLY = {"declaration_impots": ("Impôts", "Remplir ou signer sa déclaration"), "cheque_energie": ("Chèque énergie", None)}
DATA = Path(__file__).resolve().parent.parent / "data"
FEELINGS = ["Positif", "Neutre", "Négatif"]
# Post is left out: too few accounts.
CHANNELS = {
    "Accueil": "À l’accueil", "Téléphone": "Au téléphone", "E-mail": "Par e-mail",
    "Démarche en ligne": "En ligne", "Compte ou espace personnel": "Dans son espace personnel",
}
ASPECTS = {
    "Accessibilité": "Accessibilité", "Information et explication": "Information/Explication",
    "Relation": "Relation", "Réactivité": "Réactivité", "Simplicité": "Simplicité/Complexité",
}
SMALLEST = 50  # A situation with fewer accounts is left out.
EXPRESSIONS = ["impossible", "attente", "aucune réponse", "merci", "à l’écoute"]
OUTAGE = (
    r"(site|service|serveur|plateforme|page|application|appli|espace)[^.!?]{0,25}"
    r"(en panne|indisponible|hors service|en maintenance|plant[ée]|ne fonctionne (pas|plus|toujours pas)"
    r"|ne marche (pas|plus|toujours pas)|inaccessible|bug)"
    r"|erreur technique|erreur (500|404|serveur|interne)|panne informatique"
)
# A topic is the service named by the person. Housing has no service of its own: its words are searched instead.
HOUSING = r"\blogements?\b|\bapl\b|\bhlm\b|loyers?\b|bailleur|prime ?r[eé]nov|france r[eé]nov|\banah\b"
NOT_HOUSING = {"ANEF", "Préfecture", "Sous-préfecture"}
TOPICS = {
    "Retraite": ({"Carsat", "CNAV", "AGIRC-ARRCO", "Info Retraite"}, {
        "Corriger son relevé de carrière": r"relevés? de carri|(corr|rectif|régularis|mise à jour)\w* (de |de ma |de la |ma |sa |son )*carri|trimestres? (manqu|non|oubli|absen)|service militaire",
        "Attendre sa pension après la demande": r"demande de (ma |sa )?(retraite|pension)|dossier de (demande de )?retraite|dossier retraite",
        "Réduire son activité avant la retraite": r"retraite progressive|cumul emploi",
        "Toucher la réversion après un décès": r"réversion|reversion",
        "Partir plus tôt, carrière longue": r"carrières? longues?|départ anticip",
    }),
    "Allocations et CAF": ({"CAF"}, {
        "L’aide au logement": r"\bapl\b|\bals\b|aides? au logement|allocations? logement",
        "La prime d’activité ou le RSA": r"primes? d.activit|\brsa\b",
        "La séparation et la pension alimentaire": r"pensions? alimentaires?|séparation|divorc|garde altern|aripa|intermédiation",
        "Un trop-perçu à rembourser": r"trop[- ]per[cç]u|indus?\b|dettes?\b|rembours\w* (à |la |de la )?caf",
        "La naissance et la garde d’enfants": r"naissance|congé parental|\bpaje\b|\bcmg\b|assistante? maternel|crèche|prepare",
    }),
    "Assurance maladie": ({"CPAM", "CNAM"}, {
        "Les indemnités d’un arrêt de travail": r"indemnit\w+ journali|\bijss?\b|arrêts? (de travail|maladie)|congé maternité|accident de travail",
        "La carte Vitale": r"cartes? vitale",
        "Le compte ameli ou Mon espace santé": r"compte ameli|espace santé|mot de passe",
        "Un remboursement de soins": r"rembours|feuilles? de soins|tiers payant",
        "L’invalidité ou le handicap": r"invalidit|handicap|maladie professionnelle|\bald\b",
    }),
    "Emploi et formation": ({"Agence France Travail (AFT)", "Mon Compte Formation"}, {
        "S’inscrire ou se réinscrire": r"m.inscri|réinscri|inscription|inscrire",
        "Entrer dans son compte formation": r"identité numérique|(cpf|compte formation).{0,120}(connect|accé|accès|bloqu)|(connect|accé|accès|bloqu).{0,120}(cpf|compte formation)",
        "Toucher ses allocations": r"allocations?|\bare\b|indemnis|paiement|versement",
        "L’attestation ou le justificatif": r"attestations?|justificatifs?|bulletins? de (salaire|paie)",
        "Le conseiller et l’accompagnement": r"conseill[eè]re?s?\b",
    }),
    "Papiers et permis": ({"France Titres - ANTS", "France Identité"}, {
        "La carte grise": r"cartes? grises?|immatriculation",
        "Le permis de conduire": r"permis",
        "L’identité numérique": r"identité numérique|france identité|application",
        "La carte d’identité ou le passeport": r"cartes? (nationale )?d.identité|passeport|\bcni\b",
        "Le changement d’adresse": r"changement d.adresse|changer d.adresse|nouvelle adresse",
    }),
    "Logement": (None, {
        "Rénover, MaPrimeRénov’": r"prime ?r[eé]nov|france r[eé]nov|\banah\b|rénovation|pompe à chaleur",
        "L’aide au logement": r"\bapl\b|\bals\b|aides? au logement|allocations? logement",
        "La demande de logement social": r"logements? soci|\bhlm\b|demande de logement",
        "Le bailleur ou le loyer": r"bailleur|propriétaire|loyers?\b",
        "Le déménagement": r"déménag|nouveau logement|nouvelle adresse",
    }),
    "Impôts": ({"Impots.gouv.fr", "Service des Impôts des particuliers", "DGFIP"}, {
        "Remplir ou signer sa déclaration": r"déclaration (de |des |d.|en ligne|papier)|signer|déclarer",
        "Joindre son centre des impôts": r"messagerie|rendez-vous|rdv|téléphon|guichet|accueil",
        "La taxe foncière et les biens": r"taxe fonci|biens? immobili|taxe d.habitation|taxe d.am",
        "Entrer dans son espace": r"mot de passe|numéro fiscal|connect",
        "Un remboursement ou un crédit d’impôt": r"rembours|crédits? d.imp|restitution|dégrèvement",
    }),
    "Chèque énergie": ({"Chèque énergie"}, {
        "Le chèque n’est pas arrivé": r"(pas|jamais|toujours|rien) .{0,25}reçu|pas eu|en attente|non reçu",
        "Demander le chèque en ligne": r"demande|formulaire|guichet",
        "Prouver son contrat d’électricité": r"attestation|contrat|fournisseur|\bedf\b|engie|facture",
        "Entrer dans son compte": r"compte|mot de passe|connect|numéro fiscal",
        "Une adresse qui a changé": r"adresse|déménag",
    }),
    "Démarches générales": ({"Service-public.gouv.fr", "Franceconnect", "Ville - Commune", "Service Central d'Etat Civil", "France services"}, {
        "Se connecter avec FranceConnect": r"france ?connect",
        "Obtenir un acte d’état civil": r"actes? de (naissance|décès|mariage)|état[- ]civil|livret de famille",
        "Signaler un changement d’adresse": r"changement d.adresse|changer (d.|mon )adresse|nouvelle adresse|déménag",
        "Joindre ou voir la mairie": r"mairie|municipal",
        "Trouver la bonne information": r"informations?|renseignements?|rubrique|chatbot|recherche",
    }),
}


def about(topic_services, housing, services, text):
    if topic_services:
        return bool(topic_services & services)
    return bool(housing.search(text)) and not services & NOT_HOUSING


def count(rows, fields):
    keys = [name for name in fields if name.startswith("Canaux Typologie")]
    patterns = {name: re.compile(rf"\b{name}\b") for name in EXPRESSIONS}
    patterns["un site en panne"] = re.compile(OUTAGE, re.IGNORECASE)
    housing = re.compile(HOUSING, re.IGNORECASE)
    situations = {(topic, name): re.compile(pattern, re.IGNORECASE) for topic, (_, found) in TOPICS.items() for name, pattern in found.items()}
    months = {f"2026-{month:02}": [0] * 3 for month in range(1, 13)}
    channels = {name: [0] * 3 for name in CHANNELS.values()}
    contacts = {name: [0] * 3 for name in ["1", "2", "3", "4", "5 ou plus"]}
    expressions = {name: [0] * 3 for name in patterns}
    aspects = {name: [0] * 3 for name in ASPECTS}
    topics = {name: [0] * 3 for name in TOPICS}
    by_situation = {key: [0] * 3 for key in situations}
    weeks = {str(FIRST_WEEK + timedelta(7 * i)): [0] * (1 + len(WEEKLY)) for i in range(104)}
    seen = set()
    for row in rows:
        day, written = row["Date de publication"], row["Écrit le"][:10]
        if row["ID expérience"] in seen or not (START <= day < END or str(FIRST_WEEK) <= written < END):
            continue
        seen.add(row["ID expérience"])
        text = unescape(f"{row['Titre']} {row['Description']}").lower().replace("'", "’")
        services = {row[f"Intitulé Typologie {i}"].strip() for i in (1, 2, 3)}
        if str(FIRST_WEEK) <= written < END:
            week = date.fromisoformat(written)
            line = weeks[str(week - timedelta(week.weekday()))]
            line[0] += 1
            for i, (topic, name) in enumerate(WEEKLY.values(), 1):
                line[i] += about(TOPICS[topic][0], housing, services, text) and (name is None or bool(situations[topic, name].search(text)))
        if not START <= day < END:
            continue
        feeling = FEELINGS.index(row["Ressenti usager"])
        months[day[:7]][feeling] += 1
        used = {name.strip() for key in keys for name in row[key].split(",") if name.strip()}
        if used:
            contacts[list(contacts)[min(5, len(used)) - 1]][feeling] += 1
        if len(used) == 1 and (name := CHANNELS.get(*used)):
            channels[name][feeling] += 1
        for name, column in ASPECTS.items():
            if row[column] in FEELINGS:
                aspects[name][FEELINGS.index(row[column])] += 1
        for name, pattern in patterns.items():
            expressions[name][feeling] += bool(pattern.search(text))
        for topic, (named, _) in TOPICS.items():
            topics[topic][feeling] += about(named, housing, services, text)
        for (topic, name), pattern in situations.items():
            by_situation[topic, name][feeling] += about(TOPICS[topic][0], housing, services, text) and bool(pattern.search(text))
    topics = {name: [sum(values), *values] for name, values in topics.items()}
    by_situation = {key: values for key, values in by_situation.items() if sum(values) >= SMALLEST}
    return months, channels, contacts, expressions, aspects, topics, by_situation, weeks


def write(name, header, table, columns=("positif", "neutre", "negatif")):
    with (DATA / f"{name}.csv").open("w", newline="") as file:
        out = csv.writer(file, lineterminator="\n")
        out.writerow([*header, *columns])
        out.writerows([*(key if isinstance(key, tuple) else [key]), *values] for key, values in table.items())


if __name__ == "__main__":
    with (open(sys.argv[1], "rb") if sys.argv[1:] else urlopen(EXPORT, timeout=120)) as raw:
        reader = csv.DictReader(TextIOWrapper(raw, encoding="utf-8-sig"), delimiter=";")
        months, channels, contacts, expressions, aspects, topics, situations, weeks = count(reader, reader.fieldnames)
    write("temoignages_par_mois", ["mois"], months)
    write("temoignages_par_canal", ["canal"], channels)
    write("temoignages_par_nombre_de_contacts", ["contacts"], contacts)
    write("temoignages_par_expression", ["expression"], expressions)
    write("temoignages_par_aspect", ["aspect"], aspects)
    write("temoignages_par_sujet", ["sujet", "total"], topics)
    write("temoignages_par_situation", ["sujet", "situation"], situations)
    write("temoignages_par_semaine", ["semaine"], weeks, ["temoignages", *WEEKLY])
    print(sum(map(sum, months.values())), "accounts")
