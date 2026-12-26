"""The sorting of charities, on fictional pages."""

import sys

import pytest

from datapoints import Edition

sys.path.insert(0, str(Edition("france", 2026).path / "scripts"))
import associations  # noqa: E402

PAGES = associations.lire()


def fact(qui, types=(), sujet="Aide", valeur="", maitre="autre"):
    return {"sujet": sujet, "condition": "", "valeur": valeur, "maitre": maitre, "qui": qui, "types": list(types)}


def test_the_example_is_fictional_and_up_to_date():
    assert PAGES == associations.exemple()
    assert all(page["site"].endswith(".example") for page in PAGES)


@pytest.mark.parametrize("fait, attendu", [
    (fact("Croix-Rouge"), True),
    (fact("Croix-Rouge", maitre="soi"), False),
    (fact("Maison des associations"), False),
    (fact("Association syndicale autorisée"), False),
    (fact("Syndicat de communes", ["association", "association"]), False),
    (fact("Les Amis du parc", ["association", "association"]), True),
    (fact("Les Amis du parc", ["association", "autre"]), False),
])
def test_who_is_a_charity(fait, attendu):
    assert associations.est_association(fait) is attendu


def test_the_name_of_a_network_is_not_food_aid():
    page = {"site": "a.example", "genre": "commune", "faits": [fact("Secours populaire", sujet="Secours populaire", valeur="friperie")]}
    ligne = associations.trier([page])[0]
    assert ligne["association"] and "Manger, trouver un abri" not in ligne["parts"]


def test_margins_draw_whole_sites():
    lignes = [{"site": f"s{k}", "oui": k < 5} for k in range(10) for _ in range(50)]
    oui, total, p, bas, haut = associations.part(lignes, lambda l: l["oui"], lambda l: True)
    assert (oui, total, p) == (250, 500, 50)
    assert bas <= 25 and haut >= 75  # 500 independent pages would give 46 to 54


def test_shares_and_links_agree_with_the_pages():
    lignes = associations.trier(PAGES)
    for r in associations.par_besoin(lignes):
        assert r["avec_association"] <= r["pages"] and r["marge_basse"] <= r["part"] <= r["marge_haute"]


def test_two_readings_of_the_need_must_agree():
    lu = lambda *b: {**fact("Croix-Rouge", valeur="logement"), "besoins": list(b)}
    assert associations.besoins_lus(lu("Manger", "Manger")) == {"Manger"}
    assert associations.besoins_lus(lu("Manger", "Se loger")) == associations.besoins_lus(lu("autre", "autre")) == set()
    assert associations.besoins_lus(fact("Croix-Rouge", valeur="logement")) == {"Se loger"}


def test_directories_stay_out_of_the_graph():
    page = {"site": "a.example", "genre": "commune", "faits": [fact(f"Association {k}", valeur="logement") for k in range(8)]}
    assert associations.trier([page])[0]["association"]
    assert not associations.trier([page])[0]["besoins_association"]
    assert associations.trier([{**page, "faits": page["faits"][:7]}])[0]["besoins_association"] == {"Se loger"}


def test_the_published_graph():
    """Figures shown on the page."""
    france = Edition("france", 2026)
    pages, reperes, controle = (france.load(f"associations_{n}") for n in ("pages", "reperes", "controle"))
    besoins = pages.besoins.str.split("|")
    assert len(pages) == 1005 and (besoins.str.len() > 1).sum() == 215
    comptes = besoins.explode().value_counts().to_dict() | pages.reseaux.dropna().str.split("|").explode().value_counts().to_dict()
    assert comptes == reperes.set_index("nom").pages.to_dict()
    assert not pages.astype(str).apply(lambda c: c.str.contains(r"http|www|\.fr")).to_numpy().any()
    justes = 100 * controle.confirmes / controle.verifies
    assert (justes >= controle.seuil)[controle.seuil.notna()].all()


def test_the_graph_needs_right_names_and_the_shares_a_full_list():
    bon, faux, oubli = ({"lu": a, "verifie": b} for a, b in (("association",) * 2, ("association", "commune"), ("autre", "association")))
    assert associations.controler([bon] * 39 + [faux]) == {"justes": 0.97, "retrouvees": 1.0, "graphe": True, "parts": True}
    incomplet = associations.controler([bon] * 60 + [oubli] * 40)
    assert incomplet["graphe"] and not incomplet["parts"]
    inexact = associations.controler([bon] * 31 + [faux] * 8)
    assert not inexact["graphe"] and not inexact["parts"]


@pytest.mark.parametrize("bons, faux, oublis, attendus", [
    (39, 1, 0, ["associations_par_besoin", "associations_liens", "associations_entre_organismes"]),
    (60, 0, 40, ["associations_par_besoin", "associations_liens"]),
    (31, 8, 0, ["associations_par_besoin"]),
])
def test_what_comes_out_follows_the_check(tmp_path, monkeypatch, bons, faux, oublis, attendus):
    sortis = []
    monkeypatch.setattr(associations, "ecrire", lambda nom, lignes: sortis.append(nom))
    pages = tmp_path / "pages.jsonl"
    pages.write_text(associations.EXEMPLE.read_text().replace(".example", ".test"))
    controle = tmp_path / "controle.csv"
    controle.write_text("lu,verifie\n" + "association,association\n" * bons + "association,commune\n" * faux + "autre,association\n" * oublis)
    associations.publier(pages, controle)
    assert sortis == attendus


def test_fictional_pages_never_reach_the_data(tmp_path):
    with pytest.raises(SystemExit):
        associations.publier(associations.EXEMPLE, tmp_path / "controle.csv")
