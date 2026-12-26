"""Count what the websites of French towns say about charities.

Input: one JSON object per page, one page per line.

    {"site": "valombre.example", "genre": "commune", "faits": [
        {"sujet": "Aide alimentaire", "condition": "", "valeur": "le mardi à 14 h",
         "maitre": "autre", "qui": "Restos du Cœur", "types": ["association", "association"]}]}

`maitre` says who the fact depends on: the site itself ("soi"), another body ("autre") or the law ("loi").
`qui` names that other body. `types` holds the two readings of its type, when there are two.
`besoins`, optional, holds two readings of the need. Without it, words decide.

    uv run python france/2026/scripts/associations.py exemple                      write the fictional pages
    uv run python france/2026/scripts/associations.py publier PAGES CONTROLE       write the tables of `data/`

The real pages are not published: the texts belong to the sites. Only totals leave this script.
"""

import csv
import json
import random
import re
import sys
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patheffects import withStroke

from datapoints import views

EDITION = Path(__file__).resolve().parent.parent
EXEMPLE = EDITION / "exemples" / "pages_fictives.jsonl"
ANNUAIRE = 8  # A page that names this many charities is a directory. It is left out of the graph.
SMALLEST = 10  # A network named on fewer pages is left out.
# Written before the check: nothing that relies on types came out below either one. The check of 26 December 2026 found
# the names right and the list incomplete, and the rule was then split. The graph shows links that were seen: its names
# must be right, and the page says that some are missing. A share of pages still needs both.
JUSTES, RETROUVEES = 0.95, 0.90

# 1. Which body is a charity.
ASSOCIATION = re.compile(
    r"associati|\basso\b|amicale|\bclub\b|comit[ée] des f[eê]tes|secours (?:pop|cath)|croix[- ]rouge|restos? du c"
    r"|restaurants du c|emma[uü]s|banque alimentaire|\badmr\b|\babrapa\b|familles rurales|l[ée]o lagrange|\bmjc\b"
    r"|maison des jeunes et de la culture|foyer (?:rural|socio)|\bcidff\b|\budaf\b|\bapf\b|adapei|\bunapei\b|soliha"
    r"|france victimes|\bspa\b|petits fr[eè]res|cimade|france terre d|ligue (?:de l|contre)|fr[ae]ncas|\bufcv\b|\bcsf\b"
    r"|\bcnl\b|\bclcv\b|que choisir|b[ée]n[ée]vol|\badil\b|apprentis d'auteuil|aurore\b|coallia|samu social|fondation"
    r"|entraide|mutualit[ée]|universit[ée] populaire|scouts|don du sang|\bada?pa\b|\bassad\b|\baide[- ]?sol", re.I)
# Left out: public bodies that carry the word, and names too general to be one charity.
EXCLUS = re.compile(
    r"[ée]tablissement français du sang|\befs\b|syndicat|communaut[ée] de communes|agglom[ée]ration"
    r"|association (?:syndicale|fonci[eè]re)|assistante? maternelle agr|service (?:de la )?vie associative"
    r"|maison des associations|mission locale", re.I)

# 2. What the fact is about. A page can speak of several needs.
BESOINS = {nom: re.compile(motif, re.I) for nom, motif in {
    "Manger, trouver un abri": r"aide alimentaire|[ée]picerie (?:sociale|solidaire)|banque alimentaire|colis alimentaire|distribution alimentaire|vestiaire|h[ée]bergement d.urgence|sans[- ]abri|maraude|accueil de jour|restos? du c|secours (?:pop|cath)|soupe",
    "Être aidé chez soi": r"aide [àa] domicile|portage de repas|repas [àa] domicile|soins? [àa] domicile|t[ée]l[ée]assistance|maintien [àa] domicile|\bssiad\b|aide[- ]m[ée]nag",
    "Vieillir, vivre avec un handicap": r"handicap|personnes? [âa]g[ée]e|seniors?\b|a[iî]n[ée]s|aidants?|\behpad\b|autonomie",
    "Se loger": r"logement|h[ée]bergement|r[ée]novation [ée]nerg|locataire|bailleur",
    "Connaître ses droits": r"acc[eè]s aux? droits?|[ée]crivain public|m[ée]diation|conciliat|aide juridi|permanence juridique|france services|conseill\w+ num[ée]rique|aide aux d[ée]marches|victimes|domiciliation",
    "Faire garder ses enfants": r"cr[eè]che|multi[- ]accueil|halte[- ]garderie|jardin d.enfants|p[ée]riscolaire|garderie|centre de loisirs|accueil de loisirs|\balsh\b|petite enfance|accueil du matin",
    "Sortir, faire du sport": r"\bsport|gymnas|foot|tennis|judo|danse|musique|th[ée][âa]tre|concert|spectacle|festival|f[eê]te|loto\b|march[ée] de no|randonn|exposition|cin[ée]ma|biblioth|m[ée]diath|carnaval|r[ée]veillon|atelier",
    "Se déplacer": r"transport|covoitur|mobilit|navette",
    "Donner, réparer": r"d[ée]ch[eè]t|ressourcerie|recyclerie|r[ée]emploi|encombrant|\btri\b|poubelle",
    "Travailler": r"emploi|insertion|chantier d.insertion|recherche de travail|demandeurs? d",
    "Déjeuner à l’école": r"cantine|restaurant scolaire|restauration scolaire",
    "État civil et papiers": r"[ée]tat civil|carte (?:nationale )?d.identit|passeport|acte de (?:naiss|mari|d[ée]c)|mariage|pacs\b|recensement|liste[s]? [ée]lectorale",
    "Urbanisme": r"urbanisme|permis de construire|d[ée]claration pr[ée]alable|\bplu\b|cadastre",
}.items()}

# For the shares, food aid is read from what the page offers. With the names of the networks in the pattern, a page would
# count as food aid because a charity is on it, and the share would prove itself: 24.5 % instead of 14.6 %.
OFFRE_ALIMENTAIRE = re.compile(
    r"aide alimentaire|[ée]picerie (?:sociale|solidaire)|colis alimentaire|distribution alimentaire|denr[ée]es"
    r"|aide vestimentaire|vestiaire|h[ée]bergement d.urgence|sans[- ]abri|maraude|accueil de jour", re.I)
PARTS = {**BESOINS, "Manger, trouver un abri": OFFRE_ALIMENTAIRE}
# The housing information agencies are charities by law and public by mission. The share is given with and without them.
ADIL = re.compile(r"\badil\b|agence d[ée]partementale d.information", re.I)
SANS_ADIL = "Se loger, sans les agences d’information sur le logement"

# 3. Which network it belongs to. Local clubs without a network are counted, not named.
RESEAUX = {nom: re.compile(motif, re.I) for nom, motif in {
    "Aide à domicile en milieu rural": r"\badmr\b", "Croix-Rouge": r"croix[- ]rouge",
    "Restos du Cœur": r"rest(?:os?|aurants?) du c", "Secours catholique": r"secours[- ]catho",
    "Secours populaire": r"secours[- ]pop", "Emmaüs": r"emma[uü]s", "Banques alimentaires": r"banques? alimentaire",
    "Familles rurales": r"famill?es? rurales?", "Maisons des jeunes": r"\bmjc\b|maison des jeunes et de la culture",
    "Soliha, améliorer son logement": r"soliha", "Droits des femmes et des familles": r"cidff|information sur les droits des femmes",
    "France Alzheimer": r"alzheimer", "Les Francas": r"francas", "France Victimes": r"victimes", "Associations familiales": r"\budaf\b",
    "Défense des consommateurs": r"que choisir", "Handicap mental, familles": r"adapei|unapei",
    "Autres aides à domicile": r"\badapa\b|\bassad\b|\bada?pah\b", "Parents d’élèves": r"parents? d.[ée]l[eè]ves|\bape[el]?\b|\bfcpe\b|\bpeep\b",
    "Comités des fêtes": r"comit[ée]s? des f[eê]tes", "Chasse et pêche": r"\bchasse|p[eê]che|aappma|acca\b",
    "Clubs d’aînés": r"a[iî]n[ée]s|g[ée]n[ée]rations? mouvement|troisi[eè]me [âa]ge|3e? [âa]ge|club de l.amiti|[âa]ge d.or",
}.items()}


def lire(chemin=EXEMPLE) -> list[dict]:
    with open(chemin, encoding="utf-8") as lignes:
        return [json.loads(ligne) for ligne in lignes]


def est_association(fait: dict) -> bool:
    """Another body acts, both readings call it a charity, and it is not a public body in disguise."""
    nom = fait["qui"] or fait["sujet"]
    if fait["maitre"] != "autre" or EXCLUS.search(nom):
        return False
    if fait.get("types"):
        return set(fait["types"]) == {"association"}
    return bool(ASSOCIATION.search(fait["qui"]) or ASSOCIATION.search(fait["sujet"]))


def besoins_lus(fait: dict) -> set[str]:
    """The need for the graph: kept when both readings agree. Age and disability are an audience, not a need."""
    lus = fait.get("besoins")
    return besoins(fait) if lus is None else set(lus) - {"autre"} if len(set(lus)) == 1 else set()


def est_annuaire(page: dict) -> bool:
    """A list of charities puts many needs side by side without linking them."""
    noms = {f["qui"] for f in page["faits"] if f["qui"] and est_association(f)}
    return len(noms) >= ANNUAIRE or bool(re.search(r"annuaire|liste|guide|associations", page.get("adresse", ""), re.I))


def besoins(fait: dict, motifs=BESOINS) -> set[str]:
    texte = " ".join((fait["sujet"], fait["valeur"], fait["condition"]))
    return {nom for nom, motif in motifs.items() if motif.search(texte)}


def trier(pages: list[dict]) -> list[dict]:
    """One row per page: the needs it speaks of, those where a charity acts, and the networks it names.

    `parts` serve the shares, `besoins_association` the graph.
    """
    lignes = []
    for page in pages:
        actives = [f for f in page["faits"] if est_association(f)]
        lignes.append({
            "site": page["site"], "genre": page["genre"], "association": bool(actives),
            "parts": set().union(*(besoins(f, PARTS) for f in page["faits"])),
            "parts_association": set().union(*(besoins(f, PARTS) for f in actives)),
            "logement_sans_adil": any("Se loger" in besoins(f) and not ADIL.search(f["qui"] + f["sujet"]) for f in actives),
            "besoins_association": set() if est_annuaire(page) else set().union(*map(besoins_lus, actives)),
            "reseaux": {nom for f in actives for nom, motif in RESEAUX.items() if motif.search(f["qui"] or f["sujet"])},
        })
    return lignes


def part(lignes, compte, parmi, tirages=400, graine=2612) -> tuple[int, int, float, float, float]:
    """Share of the pages `parmi` where `compte` holds, with its 95 % margin.

    Pages of one site look alike, so whole sites are drawn again, not pages.
    """
    sites = defaultdict(lambda: [0, 0])
    for ligne in lignes:
        if parmi(ligne):
            sites[ligne["site"]][0] += bool(compte(ligne))
            sites[ligne["site"]][1] += 1
    paires = list(sites.values())
    oui, total = (sum(p[k] for p in paires) for k in (0, 1))
    if not total:
        return 0, 0, float("nan"), float("nan"), float("nan")
    hasard = random.Random(graine)
    tires = []
    for _ in range(tirages):
        lot = hasard.choices(paires, k=len(paires))
        tires.append(100 * sum(p[0] for p in lot) / sum(p[1] for p in lot))
    tires.sort()
    return oui, total, 100 * oui / total, tires[int(0.025 * tirages)], tires[int(0.975 * tirages)]


def par_besoin(lignes) -> list[dict]:
    """For each need: among the pages that speak of it, those where a charity acts."""
    comptes = {nom: (lambda l, nom=nom: nom in l["parts_association"], lambda l, nom=nom: nom in l["parts"]) for nom in PARTS}
    comptes[SANS_ADIL] = (lambda l: l["logement_sans_adil"], lambda l: "Se loger" in l["parts"])
    resultat = []
    for nom, (compte, parmi) in comptes.items():
        oui, total, p, bas, haut = part(lignes, compte, parmi)
        if total:
            resultat.append({"besoin": nom, "pages": total, "avec_association": oui,
                             "part": round(p, 1), "marge_basse": round(bas, 1), "marge_haute": round(haut, 1)})
    return sorted(resultat, key=lambda r: -r["part"])


def liens(lignes, minimum=SMALLEST) -> list[dict]:
    """Edges of the graph: two needs on one page, or a network and a need."""
    entre, avec, reseaux = Counter(), Counter(), Counter()
    for ligne in lignes:
        cites = ligne["besoins_association"]
        if cites:
            entre.update(combinations(sorted(cites), 2))
            reseaux.update(ligne["reseaux"])
            avec.update((r, b) for r in ligne["reseaux"] for b in cites)
    return ([{"nature": "besoin et besoin", "de": a, "vers": b, "pages": n} for (a, b), n in entre.most_common()]
            + [{"nature": "réseau et besoin", "de": r, "vers": b, "pages": n} for (r, b), n in avec.most_common()
               if reseaux[r] >= minimum])


def placer(lignes, minimum=SMALLEST, graine=3) -> dict:
    """Give every need, network and page a place.

    Two needs come closer when they often share a page. A network goes near the needs it serves. A page goes to the
    middle of what it speaks of, then dots push one another away so that none is hidden. Distances are not measures.
    """
    retenus = Counter(r for l in lignes for r in l["reseaux"] if l["besoins_association"])
    reseaux = [r for r, n in retenus.most_common() if n >= minimum]
    pages = [(sorted(l["besoins_association"]), [r for r in reseaux if r in l["reseaux"]]) for l in lignes if l["besoins_association"]]
    nombre = Counter(b for cites, _ in pages for b in cites)
    noms = [b for b, _ in nombre.most_common()]
    ensemble = Counter(paire for cites, _ in pages for paire in combinations(cites, 2))
    hasard = np.random.default_rng(graine)

    voulu = np.ones((len(noms), len(noms)))
    for (a, b), n in ensemble.items():
        i, j = noms.index(a), noms.index(b)
        voulu[i, j] = voulu[j, i] = 1 - min(0.62, n / (min(nombre[a], nombre[b]) ** 0.5 * 14))
    voulu *= 11.5
    np.fill_diagonal(voulu, 0)
    meilleur, ecart_min = None, np.inf
    for _ in range(40):
        y = hasard.normal(0, 4, (len(noms), 2))
        for tour in range(500):
            ecart = y[:, None] - y[None]
            loin = np.sqrt((ecart ** 2).sum(-1)) + 1e-6
            y -= 0.02 * (((loin - voulu) / loin)[..., None] * ecart).sum(1) * (1 - tour / 520)
        ecart = ((np.sqrt(((y[:, None] - y[None]) ** 2).sum(-1)) - voulu) ** 2).sum()
        if ecart < ecart_min:
            meilleur, ecart_min = y.copy(), ecart
    centre = meilleur - meilleur.mean(0)
    besoin = centre @ np.linalg.svd(centre)[2].T * np.array([1.35, 1.0])

    reseau = np.zeros((len(reseaux), 2))
    for i, r in enumerate(reseaux):
        poids = np.array([sum(b in cites and r in rs for cites, rs in pages) for b in noms], float) ** 1.3
        proche = besoin[poids.argmax()]
        dehors = proche / (np.linalg.norm(proche) + 1e-6)
        reseau[i] = poids @ besoin / poids.sum() * 0.75 + proche * 0.25 + dehors * 1.9 + hasard.normal(0, 0.3, 2)
    for _ in range(400):
        reseau = ecarter(reseau, 1.75, 0.25)

    but = np.array([np.average([besoin[noms.index(b)] for b in cites] + [reseau[reseaux.index(r)] for r in rs], axis=0,
                               weights=[1.0] * len(cites) + [1.2] * len(rs)) for cites, rs in pages])
    place = but + hasard.normal(0, 0.7, but.shape)
    rayon = np.array([0.098 if len(cites) < 2 else 0.135 for cites, _ in pages])
    for tour in range(300):
        place = ecarter(place + (but - place) * 0.035 * (1 - tour / 430), (rayon[:, None] + rayon[None]) * 1.12, 0.42)
    return {"besoins": dict(zip(noms, besoin.round(2).tolist())), "reseaux": dict(zip(reseaux, reseau.round(2).tolist())),
            "tailles": {r: retenus[r] for r in reseaux},
            "pages": [{"x": round(x, 2), "y": round(y, 2), "besoins": cites} for (x, y), (cites, _) in zip(place.tolist(), pages)]}


def relire(edition) -> dict:
    """The published graph, from the tables of `data/`."""
    pages, reperes = edition.load("associations_pages"), edition.load("associations_reperes")
    places = {nature: {r.nom: (r.x, r.y) for r in groupe.itertuples()} for nature, groupe in reperes.groupby("nature")}
    return {"besoins": places["besoin"], "reseaux": places["réseau"], "tailles": reperes.set_index("nom").pages.to_dict(),
            "pages": [{"x": p.x, "y": p.y, "besoins": p.besoins.split("|")} for p in pages.itertuples()]}


def ecarter(points, distance, force):
    """Push apart the points that are closer than `distance`."""
    ecart = points[:, None] - points[None]
    loin = np.sqrt((ecart ** 2).sum(-1)) + 1e-6
    trop = np.maximum(0, distance - loin)
    np.fill_diagonal(trop, 0)
    return points + (ecart / loin[..., None] * trop[..., None] * force).sum(1)


def dessiner(graphe: dict, titre: str):
    """One dot per page. Size and shape repeat what color says."""
    figure, axe = plt.subplots(figsize=(11, 8))
    for page in graphe["pages"]:
        for b in page["besoins"] if len(page["besoins"]) > 1 else []:
            axe.plot(*zip((page["x"], page["y"]), graphe["besoins"][b]), color=views.BLUE_SOFT, linewidth=0.4, alpha=0.35, zorder=1)
    for plusieurs, couleur, taille, nom in ((False, views.BLUE_SOFT, 10, "page sur un seul besoin"), (True, views.BLUE_DEEP, 24, "page qui en croise plusieurs")):
        points = [(p["x"], p["y"]) for p in graphe["pages"] if (len(p["besoins"]) > 1) == plusieurs]
        if points:
            axe.scatter(*zip(*points), s=taille, color=couleur, label=nom, zorder=2)
    # A label takes the side of its ring that touches the fewest others. Sizes are estimates, in units of the drawing.
    boites = [(x - 0.125 * len(b), y - 0.4, x + 0.125 * len(b), y + 0.4) for b, (x, y) in graphe["besoins"].items()]
    boites += [(x - 0.35, y - 0.35, x + 0.35, y + 0.35) for x, y in graphe["reseaux"].values()]
    for k, (r, (x, y)) in enumerate(graphe["reseaux"].items()):
        axe.scatter(x, y, s=60 + 3 * graphe["tailles"][r], facecolor="white", edgecolor=views.GOLD, linewidth=2.5, zorder=3, label=None if k else "réseau d’associations")
        long, choix = 0.17 * len(r), []
        for dx, dy, cote in ((0, 0.75, "center"), (0, -0.75, "center"), (0.55, 0, "left"), (-0.55, 0, "right")):
            gauche = x + dx - {"center": long / 2, "left": 0, "right": long}[cote]
            boite = (gauche, y + dy - 0.25, gauche + long, y + dy + 0.25)
            touche = sum(max(0, min(boite[2], b[2]) - max(boite[0], b[0])) * max(0, min(boite[3], b[3]) - max(boite[1], b[1])) for b in boites)
            choix.append((touche, len(choix), dx, dy, cote, boite))
        _, _, dx, dy, cote, boite = min(choix)
        boites.append(boite)
        axe.text(x + dx, y + dy, r, ha=cote, va="center", fontsize=8, color=views.GOLD_DEEP, zorder=6, path_effects=[withStroke(linewidth=3, foreground="white")])
    for b, (x, y) in graphe["besoins"].items():
        axe.text(x, y, b, ha="center", va="center", fontsize=11, zorder=5, path_effects=[withStroke(linewidth=4, foreground="white")])
    axe.invert_yaxis()
    axe.set_title(titre)
    axe.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, 0), ncols=3)
    axe.set_aspect("equal")
    axe.axis("off")
    return figure


def entre_organismes(pages) -> list[dict]:
    """Share of the pages of each kind of site with a fact that depends on another kind of body."""
    lues, citent = Counter(), Counter()
    for page in pages:
        lues[page["genre"]] += 1
        types = {f["types"][0] for f in page["faits"]
                 if f["maitre"] == "autre" and f.get("types") and len(set(f["types"])) == 1}
        citent.update((page["genre"], t) for t in types if t not in (page["genre"], "autre"))
    return [{"de": de, "vers": vers, "pages": n, "pages_lues": lues[de], "part": round(100 * n / lues[de], 1)}
            for (de, vers), n in citent.most_common()]


def controler(verifies: list[dict]) -> dict:
    """Compare the types with a blind check. `verifies` has two columns: `lu` and `verifie`."""
    dits = [v for v in verifies if v["lu"] == "association"]
    vrais = [v for v in verifies if v["verifie"] == "association"]
    bons = sum(v["verifie"] == "association" for v in dits)
    justes, retrouvees = bons / max(1, len(dits)), bons / max(1, len(vrais))
    return {"justes": round(justes, 2), "retrouvees": round(retrouvees, 2),
            "graphe": justes >= JUSTES, "parts": justes >= JUSTES and retrouvees >= RETROUVEES}


def exemple(graine=7) -> list[dict]:
    """Fictional pages, drawn at random. They run the whole notebook and say nothing about France."""
    hasard = random.Random(graine)
    cas = [
        ("Aide alimentaire", "distribution le mardi", "Restos du Cœur", "association"),
        ("Colis alimentaire", "sur rendez-vous", "Croix-Rouge", "association"),
        ("Aide à domicile", "ménage et repas pour personnes âgées", "ADMR", "association"),
        ("Portage de repas", "pour les seniors", "Communauté de communes du Val", "interco"),
        ("Logement", "conseils pour adapter son logement au handicap", "Soliha", "association"),
        ("Transport", "navette pour les aînés", "Club des aînés", "association"),
        ("Accueil de loisirs", "pendant les vacances", "Familles rurales", "association"),
        ("Fête du village", "bal et repas", "Comité des fêtes", "association"),
        ("Allocation d’autonomie", "dossier à retirer", "Conseil départemental", "departement"),
        ("Accès aux droits", "permanence le jeudi", "France Victimes", "association"),
        ("Ressourcerie", "dépôt d’objets", "Emmaüs", "association"),
        ("Permis de construire", "réponse en deux mois", "", ""),
        ("Carte d’identité", "sur rendez-vous", "", ""),
        ("Cantine", "inscription en juin", "", ""),
        ("Salle des associations", "location", "Maison des associations", "commune"),
    ]
    pages = []
    for k in range(400):
        genre = "commune" if k % 5 else "interco"
        faits = []
        for sujet, valeur, qui, nature in hasard.sample(cas, hasard.choice([1, 1, 2, 3])):
            second = "autre" if nature and hasard.random() < 0.08 else nature  # the two readings disagree now and then
            faits.append({"sujet": sujet, "condition": "", "valeur": valeur, "maitre": "autre" if qui else "soi",
                          "qui": qui, "types": [nature, second] if nature else []})
        pages.append({"site": f"{genre}-{k % 80:02d}.example", "genre": genre, "faits": faits})
    return pages


def ecrire(nom: str, lignes: list[dict]) -> None:
    with (EDITION / "data" / f"{nom}.csv").open("w", newline="", encoding="utf-8") as fichier:
        sortie = csv.DictWriter(fichier, lignes[0].keys(), lineterminator="\n")
        sortie.writeheader()
        sortie.writerows(lignes)
    print(nom, len(lignes))


def publier(chemin: str, controle: str) -> None:
    pages = lire(chemin)
    if any(p["site"].endswith(".example") for p in pages):
        sys.exit("Fictional pages: nothing is written to data/.")
    with open(controle, newline="", encoding="utf-8") as fichier:
        verdict = controler(list(csv.DictReader(fichier)))
    print(verdict)
    locales = [p for p in pages if p["genre"] in ("commune", "interco")]
    lignes = trier(locales)
    # The shares by need rely on the words of the names as long as the typed list is incomplete.
    sans_types = [{**p, "faits": [{**f, "types": []} for f in p["faits"]]} for p in locales]
    ecrire("associations_par_besoin", par_besoin(lignes if verdict["parts"] else trier(sans_types)))
    if verdict["graphe"]:
        ecrire("associations_liens", liens(lignes))
    if verdict["parts"]:
        ecrire("associations_entre_organismes", entre_organismes(pages))


if __name__ == "__main__":
    match sys.argv[1:]:
        case ["exemple"]:
            EXEMPLE.parent.mkdir(exist_ok=True)
            EXEMPLE.write_text("".join(json.dumps(p, ensure_ascii=False) + "\n" for p in exemple()), encoding="utf-8")
        case ["publier", chemin, controle]:
            publier(chemin, controle)
        case _:
            sys.exit(__doc__)
