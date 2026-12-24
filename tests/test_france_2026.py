"""Figures shown on bayesimpact.org/datapoints/france/2026."""

from datapoints import Edition, metrics

france = Edition("france", 2026)
FEELINGS = ["negatif", "neutre", "positif"]


def test_food_searches():
    food = france.load("recherches_alimentation", "categorie").recherches
    assert round(100 * food.iloc[:2].sum() / food.sum(), 1) == 26.7


def test_empty_searches():
    empty = france.load("recherches_sans_adresse", "recherche")
    assert metrics.percent(empty.sans_resultat, empty.total)["Frigos solidaires"] == 90


def test_desk_is_the_best_rated_channel():
    positive = metrics.share(france.load("temoignages_par_canal", "canal"), "positif", FEELINGS)
    assert positive.idxmax() == "À l’accueil" and positive.max() == 61


def test_more_contacts_more_negative():
    contacts = france.load("temoignages_par_nombre_de_contacts", "contacts")
    assert list(metrics.share(contacts, "negatif", FEELINGS)) == [59, 67, 81, 89, 88]


def test_what_helped():
    helped = france.load("deblocages")
    assert helped.recits.sum() == 309
    assert list(metrics.percent(helped.recits, 309)) == [24, 5, 19, 8, 3, 21, 20]


def test_no_small_regional_count():
    regions = france.load("recherches_par_region", "region")
    assert regions.min().min() >= 30
