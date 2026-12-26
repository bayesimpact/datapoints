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
    croise = associations.croisements(lignes)
    assert croise["sur_ce_besoin"] + croise["autres_pages"] == croise["pages"] <= sum(l["association"] for l in lignes)


def test_nothing_by_type_below_the_threshold():
    bon, faux = {"lu": "association", "verifie": "association"}, {"lu": "association", "verifie": "commune"}
    assert associations.controler([bon] * 39 + [faux])["publiable"]
    assert not associations.controler([bon] * 31 + [faux] * 8)["publiable"]


def test_fictional_pages_never_reach_the_data(tmp_path):
    with pytest.raises(SystemExit):
        associations.publier(associations.EXEMPLE, tmp_path / "controle.csv")
