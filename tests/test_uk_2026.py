"""Figures shown on bayesimpact.org/datapoints/uk/2026, and totals written in the publications themselves."""

import pytest

from datapoints import Edition, metrics

uk = Edition("uk", 2026)


def test_children_in_temporary_accommodation():
    homes = uk.load("temporary_accommodation", "quarter_end")
    last = homes.loc["2026-06"]
    assert (last.households, last.families, last.children, last.families_in_bed_and_breakfast) == (136280, 86840, 178690, 1750)
    assert homes.children.idxmax() == "2026-06" and homes.children.first_valid_index() == "2004-06"


def test_reasons_add_up_to_households_owed_help():
    duties = uk.load("homelessness_duties").iloc[-1]
    assert (duties.assessed, duties.owed_help, duties.at_risk_of_losing_home, duties.already_homeless) == (89260, 80600, 38750, 41850)
    reasons = uk.load("homelessness_reasons").groupby("reason").households.sum()
    assert reasons.sum() == pytest.approx(80600, abs=120)
    assert list(metrics.percent(reasons.nlargest(3), 80600)) == [29, 25, 13]


def test_regions_add_up_and_london_leads():
    places = uk.load("homelessness_by_council")
    regions = places[(places.level == "region") & places.code.notna()].set_index("area")
    assert len(regions) == 9 and regions.households_in_temporary_accommodation.sum() == pytest.approx(136280, abs=50)
    assert round(1000 / regions.per_1000_households["London"]) == 47
    councils = places[places.level == "council"].set_index("area")
    assert councils.per_1000_households.idxmax() == "Newham" and councils.per_1000_households.max() == 61.5


def test_no_small_count_for_a_council():
    places = uk.load("homelessness_by_council")
    councils = places[places.level == "council"]
    complaints = uk.load("complaints_by_council").complaints
    for counts in (councils.households_in_temporary_accommodation, councils.assessed, councils.owed_help, complaints):
        assert not counts.between(1, 4).any()


def test_nations_are_counted_apart():
    last = uk.load("children_by_nation").groupby("nation").last()
    assert last.children.to_dict() == {"England": 178690, "Northern Ireland": 4808, "Scotland": 10715, "Wales": 2179}
    assert last.who_is_counted.nunique() == 4


def test_pip_wait():
    wait = uk.load("pip_wait", "month")
    assert len(wait) == 163
    assert list(wait.loc["2026-10", ["return_form", "assessment", "decision_after_assessment", "whole_claim"]]) == [3, 11, 1, 17]
    recent = wait.loc["2019-01":].whole_claim
    assert (recent.max(), recent.idxmax()) == (26, "2021-08")
    assert (wait.whole_claim.max(), wait.whole_claim.idxmax()) == (42, "2014-07")


def test_scottish_wait():
    wait = uk.load("scotland_disability_wait", "month").median_working_days
    assert (wait["2025-03"], wait["2026-10"]) == (35, 82)


def test_tax_calls():
    calls = uk.load("tax_phone", "month")
    assert len(calls) == 19
    year = calls.loc["2026-01":"2026-10"].over_10_minutes_percent
    assert (year.idxmax(), year.max(), year["2026-09"], year["2026-10"]) == ("2026-06", 50.0, 36.3, 45.9)
    # The publication gives 14.601 + 1.177 = 15.778 million calls received from April to October 2026.
    assert calls.loc["2026-04":].received_millions.sum() == pytest.approx(15.778, abs=0.002)
    # Its mean wait, 10:23, is weighted by the calls an adviser answered: the wait only counts these calls.
    spring = calls.loc["2026-04":]
    mean = (spring.average_wait_seconds * spring.answered_by_adviser_millions).sum() / spring.answered_by_adviser_millions.sum()
    assert mean == pytest.approx(10 * 60 + 23, abs=2)
    share = (spring.over_10_minutes_percent * spring.answered_by_adviser_millions).sum() / spring.answered_by_adviser_millions.sum()
    assert share == pytest.approx(43.2, abs=0.1)


def test_passports():
    last = uk.load("passports", "quarter").loc["2026 Q3"]
    assert (last.issued, last.nothing_missing, last.something_missing) == (1365678, 1084593, 281085)
    assert round(100 * last.within_3_weeks / last.nothing_missing, 1) == 99.7
    assert round(100 * last.asked_within_3_weeks / last.asked_for_more, 1) == 99.5
    assert list(uk.load("passports", "quarter").gap_in_published_total.loc[lambda gap: gap != 0].index) == ["2026 Q1"]


def test_unclaimed_benefits():
    benefits = uk.load("benefit_take_up", "benefit")
    assert list(benefits.claimed_percent) == [62, 83, 72]
    credit = benefits.loc["Pension Credit"]
    assert (credit.families_not_claiming_at_most, credit.unclaimed_billion_pounds_at_most, credit.average_unclaimed_pounds) == (900000, 2.4, 2500)


def test_surveys():
    answers = uk.load("benefit_users").pivot(index="question", columns="benefit", values="percent")
    assert answers.shape == (9, 9)
    assert answers.loc["Satisfied with the service", "All"] == 88
    assert answers.loc["Did not have to explain the same thing again", "All"] == 64
    assert len(uk.load("tax_users")) == 14


def test_complaints():
    subjects = uk.load("complaints_by_subject", "subject").complaints
    outcomes = uk.load("complaints_by_outcome", "outcome").complaints
    assert (subjects.sum(), outcomes.sum(), outcomes["Upheld"]) == (27625, 22006, 3707)
    assert list(subjects.index[:2]) == ["Education and Children's Services", "Housing"]


def test_what_councils_agree_to_do():
    remedies = uk.load("ombudsman_housing_remedies")
    assert set(remedies.upheld) == {561} and set(remedies.remedy_described) == {424}
    assert list(metrics.percent(remedies.decisions, 424)) == [78, 79, 33, 19]


def test_appeals():
    appeals = uk.load("benefit_appeals").set_index(["financial_year", "quarter", "benefit"])
    pip = appeals.loc["2026/27", "Q2", "Personal Independence Payment"]
    assert (pip.decision_changed_percent, round(100 * pip.decision_changed / pip.decided_at_hearing)) == (67, 67)
    waiting = uk.load("benefit_appeals_open")["all"]
    assert waiting.iloc[-1] == 144741 and round(100 * (waiting.iloc[-1] / waiting.iloc[-5] - 1)) == 72


def test_after_a_pip_decision():
    after = uk.load("pip_after_decision", "initial_decision")
    refused = after.loc["Disallowed following a PIP assessment"]
    assert list(refused.iloc[:5]) == [1749470, 599130, 1640, 72360, 520190]
    assert refused.changed_then_appeals + refused.unchanged_then_appeals == 220250
    for name in ("decisions", "reconsiderations", "changed_then_appeals", "unchanged_then_appeals"):
        assert after[name].iloc[:2].sum() == pytest.approx(after.loc["Total", name], abs=20)
    for changed, kept, percent in (("award_changed", "award_unchanged", "award_changed_percent"),
                                   ("unchanged_then_appeals_overturned", "unchanged_then_appeals_upheld", "unchanged_then_appeals_overturned_percent")):
        assert (round(100 * after[changed] / (after[changed] + after[kept])) == after[percent]).all()


def test_education_plans():
    plans = uk.load("education_plans").set_index(["area", "year"])
    assert plans.loc[("England", 2025), "within_20_weeks_percent"] == 46.1
    assert plans.loc[("England", 2025), "average_weeks"] == 25.6
    # Written in the headlines of the ministry's release. The wait is measured on another count.
    assert plans.loc[("England", 2025), "plans_issued"] == 110708 and plans.loc[("England", 2019), "plans_issued"] == 53899
    assert plans.loc[("England", 2025), "plans_timed"] == 102203
    regions = plans.drop("England").groupby("year").plans_issued.sum()
    assert (regions == plans.loc["England"].plans_issued).all()


def test_hospital_wait():
    wait = uk.load("hospital_wait", "month")
    assert len(wait) == 231 and wait.index[0] == "2007-08"
    # Written in NHS England's press notice of 10 December 2026.
    last, before = wait.loc["2026-10"], wait.loc["2025-10"]
    assert (last.within_18_weeks_percent, last.over_52_weeks, last.median_weeks) == (65.8, 119966, 12.1)
    assert last.waiting - before.waiting == 1283
    assert round(last.within_18_weeks_percent - before.within_18_weeks_percent, 1) == 4.0
    # From the counts: November 2015 rounds to 92.0% but is just below the standard.
    assert wait.index[wait.within_18_weeks / wait.waiting >= 0.92][-1] == "2015-09"


def test_every_table_has_its_source():
    listed = uk.load("sources")
    assert set(listed.table) == set(uk.tables) - {"sources", "mapping"}
    assert not listed.isna().any().any()


def test_january_is_the_busiest_month_since_2023():
    calls = uk.load("tax_calls_by_month", "month").calls_received
    assert len(calls) == 67 and calls["2025-03"] == 2957095
    busiest = {year: calls[calls.index.str.startswith(str(year))].idxmax() for year in range(2022, 2027)}
    assert busiest == {2022: "2022-05", 2023: "2023-01", 2024: "2024-01", 2025: "2025-01", 2026: "2026-01"}
    recent = uk.load("tax_phone", "month").received_millions
    assert ((calls[recent.index] / 1e6).round(3) == recent).all()


def test_online_questions():
    """A post counts once three readings agree."""
    questions = uk.load("online_questions", "situation")
    assert list(questions.messages) == [87, 56, 46, 43, 40, 33, 33, 31, 31] and questions.messages.sum() == 400
    assert questions.counted_by_mistral.sum() == 497


def test_councils_without_a_figure():
    councils = uk.load("homelessness_by_council").query("level == 'council'").set_index("area")
    assert len(councils) == 296 and councils.per_1000_households.isna().sum() == 12
    assert round(1000 / councils.per_1000_households["Newham"]) == 16


def test_days_without_online_services():
    services = uk.load("dwp_online_services", "service")
    assert services.days.to_dict() == {"Universal Credit": 6, "State Pension": 8, "Child Maintenance": 8, "Pension Credit applications": 8, "Tell Us Once": 22}
    assert set(services.offline_since.astype(str).str[:10]) == {"2026-11-26"}
