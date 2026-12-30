"""Figures shown on bayesimpact.org/datapoints/france/2026."""

from datetime import date

from datapoints import Edition, metrics, ontology, views

france = Edition("france", 2026)
FEELINGS = ["negatif", "neutre", "positif"]


def test_food_searches():
    food = france.load("recherches_alimentation", "categorie").recherches
    assert round(100 * food.iloc[:2].sum() / food.sum(), 1) == 26.7


def test_empty_searches():
    empty = france.load("recherches_sans_adresse", "recherche")
    assert metrics.percent(empty.sans_resultat, empty.total)["Frigos solidaires"] == 90


def test_accounts_of_the_year():
    months = france.load("temoignages_par_mois", "mois")
    listed = france.load("sources", "source").volume["Services Publics +"]
    assert months.to_numpy().sum() == listed == 39629
    assert months.loc["2026-12"].sum() == 2798
    assert list(metrics.percent(months.sum(), listed)) == [28, 8, 64]


def test_ants_closure():
    weeks = france.load("temoignages_ants_par_semaine", "semaine")
    assert list(weeks.loc["2026-04-27"]) == [112, 36]
    before = weeks.loc[:"2026-04-20"]
    assert len(before) == 16 and list(before.sum()) == [1527, 38]


def test_desk_is_the_best_rated_channel():
    positive = metrics.share(france.load("temoignages_par_canal", "canal"), "positif", FEELINGS)
    assert positive.idxmax() == "À l’accueil" and positive.max() == 61


def test_more_contacts_more_negative():
    contacts = france.load("temoignages_par_nombre_de_contacts", "contacts")
    assert list(metrics.share(contacts, "negatif", FEELINGS)) == [59, 67, 82, 90, 88]


def test_what_helped():
    helped = france.load("deblocages")
    assert helped.recits.sum() == 309
    assert list(metrics.percent(helped.recits, 309)) == [24, 5, 19, 8, 3, 21, 20]


def test_no_small_regional_count():
    regions = france.load("recherches_par_region", "region")
    assert regions.min().min() >= 30


def test_a_search_every_eight_seconds():
    searches = france.load("sources", "source").volume["Soliguide, avec Solinum"]
    assert round((347 * 24 * 3600) / searches) == 8  # 1 January to 13 December


def test_searches_without_the_robot():
    listed = france.load("sources", "source").volume
    robot = france.load("recherches_robot_noel").recherches_du_robot
    people = listed["Soliguide, avec Solinum, sans les recherches automatisées"]
    assert listed["Soliguide, avec Solinum, toutes les recherches lues"] - robot.sum() == people == 4049683
    assert round((359 * 24 * 3600) / people) == 8  # 1 January to 25 December


def test_searches_at_night():
    hours = france.load("recherches_par_heure", "heure").recherches
    closed = hours[(hours.index < 8) | (hours.index >= 18)].sum()
    assert closed == 1249452 and metrics.percent(closed, hours.sum()) == 34
    assert round(334 * 3600 / hours[4]) == 40


def test_months_and_hours_count_the_same_searches():
    months = france.load("recherches_par_mois", "mois").recherches.sum()
    food = france.load("recherches_alimentation").recherches.sum()
    assert months == france.load("recherches_par_heure").recherches.sum() == food == 3650868


def test_water_in_august():
    water = france.load("recherches_par_mois", "mois").fontaines_a_eau
    assert water.idxmax() == "2026-08" and int(water.max() / water["2026-01"]) == 12


def test_food_five_summers():
    summers = france.load("recherches_par_ete", "annee")
    assert list(metrics.percent(summers.alimentation, summers.recherches)) == [28, 28, 28, 32, 37]


def test_words_and_outages():
    words = france.load("temoignages_par_expression", "expression")
    assert words.loc["un site en panne", FEELINGS].sum() == 1416


def test_topics_and_situations():
    topics = france.load("temoignages_par_sujet", "sujet")
    assert (topics[FEELINGS].sum(axis=1) == topics.total).all()
    assert topics.total.idxmax() == "Papiers et permis" and topics.total.max() == 5123
    assert metrics.share(topics, "negatif", FEELINGS)["Assurance maladie"] == 66
    situations = france.load("temoignages_par_situation")
    assert situations[FEELINGS].sum(axis=1).min() >= 50


def test_accounts_follow_the_official_calendar():
    weeks = france.load("temoignages_par_semaine", "semaine")
    assert len(weeks) == 104
    # The nine weeks of online filing, in 2025 and in 2026.
    for first, last, start, end in [("2024-12-30", "2025-12-22", "2025-04-07", "2025-06-02"), ("2025-12-29", "2026-12-21", "2026-04-06", "2026-06-01")]:
        year, filing = (weeks.declaration_impots.loc[a:b] for a, b in [(first, last), (start, end)])
        assert len(filing) == 9 and round(100 * filing.sum() / year.sum()) == 80
    # Voucher requests closed on 28 February 2026 and opened again on 1 April. The first week of March still counts 15 accounts.
    voucher = weeks.cheque_energie
    assert voucher.loc["2026-01-05":"2026-02-23"].min() == 15 and list(voucher.loc["2026-03-02":"2026-03-30"]) == [15, 4, 5, 5, 20]
    assert voucher.loc["2025-11-03":"2025-11-17"].sum() == 143 and voucher.loc["2026-03-30":"2026-05-25"].sum() == 192


def test_public_defender_survey():
    survey = france.load("defenseur_des_droits").pivot(index="reponse", columns="annee", values="pourcent")
    assert sorted(map(tuple, survey.to_numpy().tolist())) == [(38, 72), (61, 39)]


def test_help_groups():
    topics = france.load("entraide_par_sujet", "sujet")
    assert topics.messages.sum() == 5163
    assert topics.drop(columns="messages").loc["Logement"].idxmax() == "joindre"
    assert topics.drop(columns="messages").loc["Retraite"].idxmax() == "papier"


def test_a_proof_involves_several_services():
    obstacles = france.load("entraide_par_difficulte", "difficulte")
    overall = france.load("entraide_conversations", "mesure").conversations
    proof = obstacles.loc["Une preuve"]
    assert obstacles.conversations.sum() == overall["Classées"] == 983
    assert metrics.percent(proof.plusieurs_services, proof.conversations) == 77
    rest = overall["Plusieurs services"] - proof.plusieurs_services
    assert metrics.percent(rest, overall["Classées"] - proof.conversations) == 35
    assert metrics.percent(overall["Suite inconnue"], overall["Classées"]) == 65


def test_no_small_count_from_help_groups():
    for name in ["entraide_par_sujet", "entraide_par_difficulte", "entraide_conversations", "entraide_situations"]:
        assert france.load(name).select_dtypes("number").min().min() >= 30


def test_life_events_and_procedures():
    events = france.load("evenements_de_vie")
    assert set(events.need) <= set(ontology.needs().index)
    assert set(events.groupby("evenement").size()) == {6}
    assert events[events.evenement == "Un enfant arrive"].service.nunique() == 4
    assert france.load("demarches_par_theme").demarches.sum() == 5604


def test_waiting_times():
    waits = france.load("delais_des_demarches")
    measures = ["jours_6_sur_10", "jours_presque_tous"]
    without, only = (waits[waits.immigration == kind] for kind in ("non", "oui"))
    assert [len(waits), len(without), len(only)] == [2989, 2683, 306]
    assert [list(group[measures].quantile(0.5, interpolation="lower").round()) for group in (waits, without, only)] == [[13, 42], [12, 37], [26, 64]]


def test_waiting_time_curve():
    slowest = france.load("delais_des_demarches").jours_presque_tous
    figure = views.hundred_dots(slowest, [1, 3, 7, 14, 30, 60, 120, 240, 480], [""] * 10, 60, "", "")
    dots = [len(column.get_offsets()) for column in figure.axes[0].collections]
    assert dots == [7, 5, 11, 9, 12, 15, 16, 13, 9, 3]
    assert sum(dots[6:]) == int(100 * (slowest > 60).mean()) == 41


def test_waiting_times_go_up():
    for name in ["delais_des_demarches", "delais_demarches_nationales"]:
        steps = france.load(name)[["jours_3_sur_10", "jours_6_sur_10", "jours_presque_tous"]]
        assert (steps.diff(axis=1).iloc[:, 1:] >= 0).all(axis=None)


def test_waiting_times_name_no_local_office():
    assert list(france.load("delais_des_demarches").columns)[0] == "immigration"
    assert len(france.load("delais_demarches_nationales")) == 6


def test_online_forms():
    forms = france.load("demarche_numerique", "mesure").valeur
    listed = france.load("sources", "source").volume["Démarche Numérique, catalogue du 26 décembre 2026"]
    assert forms[["Ouverts", "Clos", "Dépubliés"]].sum() == forms["Formulaires au catalogue"] == listed == 45731
    assert forms["Dont avec trois durées"] == len(france.load("delais_des_demarches"))


def test_opening_cards():
    listed = france.load("sources", "source")
    asked = listed[listed.unite == "personnes interrogées"].volume
    assert listed.volume["Soliguide, avec Solinum, toutes les recherches lues"] == 5360034
    assert listed.volume["Groupes d’entraide en ligne, le 24 décembre 2026"] == 8484
    assert listed.volume["Sites de communes et d’intercommunalités, pages tirées au hasard"] == 20796
    assert len(asked) == 4 and asked.sum() == 16838


def test_what_helped_by_outcome():
    outcomes = france.load("deblocages").groupby("issue").recits.sum()
    assert outcomes.to_dict() == {
        "réponse du service public": 89, "coup de main": 91, "nouvelle tentative réussie": 66, "non précisé": 63,
    }


def test_days_of_waiting():
    assert (date(2026, 12, 9) - date(2026, 9, 8)).days == 92


def test_mutual_aid_situations():
    """A situation counts once three readings agree."""
    situations = france.load("entraide_situations", "situation")
    assert list(situations.messages) == [56, 37, 34, 33, 30]
    assert (situations.messages <= situations.comptes_par_mistral).all()


def test_google_trends():
    trends = france.load("google_trends", "recherche")
    assert len(trends) == france.load("sources", "source").volume["Google Trends, France"] == 49
    assert trends[trends.sur_la_page == "oui"].reserve.isna().all()
    since_2022 = (100 * (trends.moyenne_2026 / trends.moyenne_2022 - 1)).round()
    shown = {"dossier MDPH": 37, "aide juridictionnelle": 26, "demande de retraite": 12, "demande logement social": 9, "demande RSA": -24, "rendez-vous CAF": -51}
    assert {term: since_2022[term] for term in shown} == shown
    # The page shows four rises and two falls. The whole list leans the other way.
    clear = since_2022[trends.reserve.isna() & (trends.moyenne_2022 > 0)]
    assert [len(clear), (clear > 0).sum(), (clear < 0).sum()] == [39, 15, 24]


def test_google_beside_soliguide():
    google = france.load("google_trends", "recherche")
    year = (100 * (google.moyenne_2026 / google.moyenne_2025 - 1)).round()
    assert list(year[["colis alimentaire", "épicerie solidaire", "aide alimentaire", "écrivain public"]]) == [6, 28, -12, -23]
    shares = france.load("recherches_colis_ecrivain").pivot(index="categorie", columns="annee")
    change = {column: (100 * (shares[column][2026] / shares[column][2025] - 1)).round().tolist() for column in shares.columns.levels[0]}
    assert shares["part_des_recherches_avec_categorie"][2022]["Colis alimentaires"] > shares["part_des_recherches_avec_categorie"][2026]["Colis alimentaires"]
    assert change == {"part_des_recherches_avec_categorie": [22, 27], "part_de_toutes_les_recherches": [34, 39]}


def test_giving_up_a_right():
    reasons = france.load("renoncement_raisons", "raison")
    assert list(reasons.pourcent) == [70, 34, 24, 23, 7, 7] and set(reasons.personnes_ayant_renonce) == {1143}


def test_rsa_estimates():
    rsa = france.load("rsa_non_recours", "mesure").valeur
    eligible, paid, unpaid, other = rsa.iloc[:4]
    assert abs(eligible - paid - unpaid) <= 10000  # published counts are rounded
    assert [round(100 * unpaid / eligible), round(100 * unpaid / (eligible + other))] == list(rsa.iloc[4:]) == [37, 33]


def test_requests_after_a_hack():
    requests = france.load("demandes_aide_cyber", "annee")
    assert [requests.demandes[2018], requests.demandes[2025], requests.demandes[2026]] == [28855, 504810, 504000]
    assert requests.periode[2026] != requests.periode[2025]
