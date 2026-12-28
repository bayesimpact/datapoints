"""Read the official files of `sources/` and write the tables of `data/`, with `sources.csv` and `datapackage.json`.

Run from the root with `uv run python uk/2026/scripts/tables.py`, after `fetch.py`.
Values are copied as published. The only calculation is the gap between a total and its parts, in `passports`.
A step stops if a file no longer has the shape we read.
"""

import csv
import json
import re
from datetime import date, timedelta
from pathlib import Path

import readers

EDITION = Path(__file__).resolve().parent.parent
SOURCES, DATA = EDITION / "sources", EDITION / "data"
MONTHS = {name: k for k, name in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
SMALLEST = 5  # Counts below this, for one council, are left blank.

GOV = "https://www.gov.uk/government/"
OGL = "Open Government Licence v3.0"
PUBLISHERS = {
    "homelessness": ("Ministry of Housing, Communities and Local Government", OGL, GOV + "statistical-data-sets/live-tables-on-homelessness"),
    "nations": ("Ministry of Housing, Communities and Local Government; Scottish Government; Welsh Government; Department for Communities (Northern Ireland)", OGL,
                "https://www.gov.scot/publications/homelessness-in-scotland-2025-26/ https://www.gov.wales/homelessness-accommodation-provision-and-rough-sleeping https://www.communities-ni.gov.uk/publications/northern-ireland-homelessness-bulletin-april-september-2026"),
    "scotland": ("Scottish Government", OGL, "https://www.gov.scot/publications/homelessness-in-scotland-2025-26/"),
    "pip": ("Department for Work and Pensions", OGL, GOV + "statistics/personal-independence-payment-statistics-to-october-2026"),
    "adp": ("Social Security Scotland", OGL, "https://www.socialsecurity.gov.scot/publications/2026/12/adult-disability-payment-statistics-to-31-october-2026"),
    "tribunals": ("Ministry of Justice", OGL, GOV + "statistics/tribunals-statistics-quarterly-july-to-september-2026"),
    "phone": ("HM Revenue and Customs", OGL, GOV + "publications/hmrc-performance-update-october-2026/hmrc-performance-data-2026-to-2027-october"),
    "tax_survey": ("HM Revenue and Customs", OGL, GOV + "publications/individuals-customer-experience-and-perceptions-survey-2025/individuals-customer-experience-and-perceptions-survey-2025"),
    "passports": ("HM Passport Office", OGL, GOV + "statistical-data-sets/migration-transparency-data"),
    "take_up": ("Department for Work and Pensions", OGL, GOV + "statistics/income-related-benefits-estimates-of-take-up-financial-year-ending-2025/income-related-benefits-estimates-of-take-up-financial-year-ending-2025"),
    "dwp_survey": ("Department for Work and Pensions", OGL, GOV + "publications/dwp-customer-experience-survey-benefit-customers-2025-to-2026/dwp-customer-experience-survey-benefit-customers-2025-to-2026"),
    "ehc": ("Department for Education", OGL, "https://explore-education-statistics.service.gov.uk/find-statistics/education-health-and-care-plans/2026"),
    "hospital": ("NHS England", OGL, "https://www.england.nhs.uk/statistics/statistical-work-areas/rtt-waiting-times/rtt-data-2026-27/"),
    "decisions": ("Local Government and Social Care Ombudsman, read by Bayes Impact", "Free re-use with acknowledgement, reproduced accurately", "https://www.lgo.org.uk/Decisions"),
    "attack": ("Department for Work and Pensions", OGL, GOV + "news/temporary-disruption-to-some-dwp-online-services"),
    "ombudsman": ("Local Government and Social Care Ombudsman", "Free re-use with acknowledgement, reproduced accurately", "https://www.lgo.org.uk/information-centre/our-data"),
}
written = []  # name, publisher, description, area, period, file


def save(name, columns, rows, publisher, description, area, period, file) -> None:
    rows = list(rows)
    assert rows and all(len(row) == len(columns) for row in rows), name
    with (DATA / f"{name}.csv").open("w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerows([columns, *rows])
    kinds = []
    for k in range(len(columns)):
        values = [row[k] for row in rows if row[k] != ""]
        kinds.append("integer" if all(type(v) is int for v in values) else "number" if all(type(v) in (int, float) for v in values) else "string")
    written.append((name, publisher, description, area, period, file, list(zip(columns, kinds))))
    print(f"{name}: {len(rows)} rows")


def number(value):
    """A published number. Blank when the source withholds it."""
    value = str(value).replace(",", "").replace("%", "").strip()
    if value in ("", "-", "*", ".", "x", "z") or re.fullmatch(r"\[[a-z]\]", value):
        return ""
    return float(value) if "." in value else int(value)


def month(value):
    found = re.fullmatch(r"([A-Z][a-z]{2})-(\d\d)", value)
    return f"20{found[2]}-{MONTHS[found[1]]:02d}" if found else None


def ods(file, sheet):
    return [row for row in readers.ods(SOURCES / file, sheet) if any(row)]


def one(pattern, page):
    """The only value of a sentence, wherever the page repeats it."""
    found = set(re.findall(pattern, page))
    assert len(found) == 1, (pattern, found)
    return found.pop()


# 1. A home -------------------------------------------------------------------------------------------------------------

def homelessness():
    quarter = re.compile(r"\d{4}(03|06|09|12)$")
    status = {"[p]": "provisional", "[r]": "revised"}

    def table(file, sheet, first):
        rows = ods(file, sheet)
        start = next(k for k, row in enumerate(rows) if row[0] == first)
        head = [re.sub(r"\s*\[note \d+\]", "", cell).strip() for cell in rows[start]]
        return head, [dict(zip(head, row)) for row in rows[start + 1:]]

    def named(head, start):
        return next(cell for cell in head if cell.startswith(start))

    def when(row):
        return f"{row['Time period code'][:4]}-{row['Time period code'][4:]}"

    file = "homelessness_series.ods"
    head, rows = table(file, "TA1", "Time period")
    rows = [row for row in rows if quarter.match(row["Time period code"])]
    keys = [named(head, start) for start in ("Households in TA  Total", "Households in TA with children  Total", "Children in TA  Total",
                                             "Households in B&Bs including shared annexes  Total", "Households in B&Bs including shared annexes  With children")]
    england = [[when(row), status.get(row["Data status"], ""), *(number(row[key]) for key in keys)] for row in rows]
    save("temporary_accommodation", ["quarter_end", "status", "households", "families", "children", "households_in_bed_and_breakfast", "families_in_bed_and_breakfast"], england,
         "homelessness", "Households, families and children housed for a time by their council, at the end of each quarter. The latest total includes an estimate for councils that did not report", "England", "March 1998 to June 2026, by quarter", file)

    head, rows = table(file, "A1", "Time period")
    save("homelessness_duties", ["quarter_ending", "status", "assessed", "owed_help", "at_risk_of_losing_home", "already_homeless"],
         [[when(row), status[row["Data status"]], *(number(row[head[k]]) for k in (3, 4, 5, 7))] for row in rows if quarter.match(row["Time period code"])],
         "homelessness", "Households assessed by their council and owed help", "England", "April 2018 to June 2026, by quarter", file)

    reasons = {
        "End of PRT  Total": "End of a private tenancy", "Family or friends no longer willing or able to accommodate": "Family or friends can no longer host",
        "Non-violent relationship breakdown with partner": "A relationship ends, without violence", "Domestic abuse  Total": "Domestic abuse",
        "Other violence or harassment": "Other violence or harassment", "End of SRT": "End of a social tenancy", "End of SH": "End of supported housing",
        "Departure from institution  Total": "Leaving an institution", "Required to leave accommodation following end of Home Office asylum support": "End of asylum housing",
        "Home no longer suitable": "Home no longer suitable", "Loss of placement or sponsorship provided through a resettlement scheme": "End of a refugee sponsorship",
        "Other reasons or not known": "Other or not known"}
    found = []
    for sheet, situation, total in (("A2P_TOTAL", "At risk of losing home", "Owed a prevention duty  Total"), ("A2R_TOTAL", "Already homeless", "Owed a relief duty  Total")):
        head, rows = table(file, sheet, "Time period")
        row = next(row for row in rows if row["Time period code"] == "202606")
        counts = {name: number(row[named(head, start)]) for start, name in reasons.items()}
        assert abs(sum(counts.values()) - number(row[total])) <= 60, sheet
        found += [[situation, name, count] for name, count in sorted(counts.items(), key=lambda item: -item[1])]
    save("homelessness_reasons", ["situation", "reason", "households"], found, "homelessness", "Why households owed help lost their last home, or may lose it", "England", "April to June 2026", file)

    file = "homelessness_councils.ods"
    first = "Organisation Identification Code"
    head, rows = table(file, "TA1", first)
    asked_head, asked = table(file, "A1", first)
    asked = {(row[first], row["Area Name"]): row for row in asked if row.get("Area Name")}
    assessed, owed = named(asked_head, "Initial assessments"), named(asked_head, "Assessed as owed a duty  Owed")
    places = {(row[head[0]], row[head[1]]): row for row in rows if row.get(head[1])}  # London is listed twice.
    lines = []
    for (code, name), row in places.items():
        level = "country" if code.startswith("E92") else "region" if code.startswith("E12") or code == "[z]" else "council"
        counts = [number(row[head[2]]), number(asked[code, name][assessed]), number(asked[code, name][owed])]
        if level == "council":
            counts = ["" if count != "" and 0 < count < SMALLEST else count for count in counts]
        lines.append([code.replace("[z]", ""), name, level, counts[0], number(row[head[4]]) if counts[0] != "" else "", *counts[1:]])
    save("homelessness_by_council", ["code", "area", "level", "households_in_temporary_accommodation", "per_1000_households", "assessed", "owed_help"], lines,
         "homelessness", "Temporary accommodation on 30 June 2026, and requests from April to June. Blank when the council did not report or under 5", "England, by council and region", "April to June 2026", file)

    # The other three nations. Each has its own law and its own age limit: these rows are not added up.
    file = "scotland_homelessness.xlsx"
    years = range(2022, 2027)
    homes, children = ([int(value) for value in next(row for row in readers.xlsx(SOURCES / file, sheet) if row and row[0] == "Scotland")[1:6]] for sheet in ("T27", "T29"))
    lines = [["England", row[0], row[4], "dependent children", row[2]] for row in england if row[0] >= "2019-01"]
    lines += [["Scotland", f"{year}-03", child, "children in the household", home] for year, home, child in zip(years, homes, children)]
    page = readers.text(SOURCES / "wales_2026_09.html")
    lines += [["Wales", "2026-09", number(one(r"([\d,]+) of these were dependent children aged under 16, which is also lower than the figure recorded on 30 September", page)), "under 16", ""]]
    date = None
    for row in ods("northern_ireland_homelessness.ods", "3_3A"):
        if found := re.fullmatch(r"([A-Z][a-z]{2})[a-z]*[ -](\d{2,4})", row[0]):
            date = f"20{found[2][-2:]}-{MONTHS[found[1]]:02d}"
        elif row[0] == "Total" and date:
            lines.append(["Northern Ireland", date, number(row[-1]), "under 18", ""])
            date = None
    save("children_by_nation", ["nation", "date", "children", "who_is_counted", "households"], lines, "nations",
         "Children in temporary accommodation in each nation, under its own law and definition. Not to be added up or ranked", "England, Scotland, Wales and Northern Ireland, separately", "2019 to October 2026, dates differ",
         "homelessness_series.ods, scotland_homelessness.xlsx, wales_2026_09.html, northern_ireland_homelessness.ods")

    average = [row for row in readers.xlsx(SOURCES / file, "T38") if row][0:]
    start = next(k for k, row in enumerate(average) if row[0].startswith("Table 38a"))
    save("scotland_days_in_temporary_accommodation", ["council", "2021-22", "2022-23", "2023-24", "2024-25", "2025-26"],
         [[row[0], *(number(value) for value in (row[1:] + [""] * 5)[:5])] for row in average[start + 2:start + 35]],
         "scotland", "Average days spent in temporary accommodation, for homelessness cases closed in the year", "Scotland, by council", "April 2021 to March 2026, by year", file)


# 2. The wait -----------------------------------------------------------------------------------------------------------

def disability():
    def monthly(sheet, width):
        rows = ods("pip.ods", sheet)
        head = next(row for row in rows if row[0] == "Month")
        body = [row for row in rows if month(row[0])]
        assert len(head) == width and all(len(row) == width for row in body), sheet
        return head, body

    _, rows = monthly("1A", 7)
    save("pip_wait", ["month", "send_form", "return_form", "assessment", "decision_after_assessment", "whole_claim", "assessment_and_decision"], [[month(row[0]), *map(number, row[1:])] for row in rows],
         "pip", "Median wait in weeks at each step of a new Personal Independence Payment claim, terminal illness excluded. Blank under 50 claims. Medians do not add up", "England and Wales", "April 2013 to October 2026, by month", "pip.ods")
    head, rows = monthly("1A_(v)", 11)
    save("pip_wait_by_region", ["month", "region", "weeks"], [[month(row[0]), region, number(value)] for row in rows for region, value in zip(head[1:], row[1:])],
         "pip", "Median wait in weeks from the first call to the decision, by region", "Nine English regions and Wales", "April 2013 to October 2026, by month", "pip.ods")
    _, rows = monthly("4A", 4)
    save("pip_reconsideration_wait", ["month", "new_claims", "moved_from_dla", "all"], [[month(row[0]), *map(number, row[1:])] for row in rows if number(row[3]) != ""],
         "pip", "Median wait in days for a mandatory reconsideration, the first step to contest a decision", "England and Wales", "To October 2026, by month", "pip.ods")
    rows = ods("pip.ods", "5A_(ii)")
    head = next(k for k, row in enumerate(rows) if row[0] == "Initial decision following a PIP assessment")
    appeals_after = ["appeals", "appeals_withdrawn", "appeals_lapsed", "appeals_overturned", "appeals_upheld", "appeals_overturned_percent", "appeals_upheld_percent"]
    for place, words in ((1, "PIP initial decisions"), (2, "MRs registered"), (8, "Award changed at MR: Appeals lodged"), (15, "Award unchanged at MR: Appeals lodged")):
        assert rows[head][place] == words, words
    # The header of the sheet says "1 April 2021", its bulletin "July 2021". The quarters of table 5D (ii) add up to the refusals from July.
    save("pip_after_decision", ["initial_decision", "decisions", "reconsiderations", "reconsiderations_withdrawn", "award_changed", "award_unchanged", "award_changed_percent", "award_unchanged_percent",
                                *(f"changed_then_{name}" for name in appeals_after), *(f"unchanged_then_{name}" for name in appeals_after)],
         [[row[0], *map(number, row[1:])] for row in rows[head + 1:head + 4]],
         "pip", "What follows a first decision on Personal Independence Payment after an assessment: mandatory reconsiderations, then appeals, split by whether the reconsideration changed the award. Rounded to 10. Recent decisions can still be contested",
         "England and Wales", "Decisions from July 2021 to June 2026, reconsiderations and appeals to September 2026", "pip.ods")

    names = {full[:3]: k for full, k in MONTHS.items()}
    lines = []
    for row in readers.xlsx(SOURCES / "scotland_adp.xlsx", "T9 Application processing times"):
        if row and (found := re.fullmatch(r"([A-Z][a-z]+) (20\d\d)", row[0])):
            lines.append([f"{found[2]}-{names[found[1][:3]]:02d}", int(row[1]), int(row[-1])])
        elif row and row[0].startswith("Table 9b"):
            break
    save("scotland_disability_wait", ["month", "decisions", "median_working_days"], lines, "adp",
         "Median wait in working days for Adult Disability Payment, which replaces PIP in Scotland. Counted from the second part of the form, so not comparable with PIP. Decisions rounded to 5", "Scotland", "March 2022 to October 2026, by month", "scotland_adp.xlsx")


def appeals():
    clean = lambda text: re.sub(r"\s*\[note \d+\]", "", text).strip()
    quarter = lambda text: re.sub(r"\s*(\(p\)|ᵖ)", "", text)
    lines = []
    for row in ods("tribunals.ods", "Table_SSCS_3"):
        if re.fullmatch(r"20\d\d/\d\d", row[0]) and clean(row[2]) in ("Total", "Personal Independence Payment", "Universal Credit") and row[0] >= "2019/20":
            lines.append([row[0], quarter(row[1]), clean(row[2]), *map(number, row[3:8])])
    save("benefit_appeals", ["financial_year", "quarter", "benefit", "decided_at_hearing", "decision_kept", "decision_kept_percent", "decision_changed", "decision_changed_percent"], lines,
         "tribunals", "Benefit appeals decided at a hearing: decision kept, or changed in favour of the person. Latest quarters are provisional", "Great Britain", "April 2019 to September 2026, by quarter and year", "tribunals.ods")
    rows = ods("tribunals.ods", "Table_SSCS_4")
    head = [clean(cell) for cell in next(row for row in rows if row[0] == "Financial Year")]
    keep = [head.index(name) for name in ("Total", "Personal Independence Payment", "Universal Credit")]
    save("benefit_appeals_open", ["financial_year", "quarter", "all", "personal_independence_payment", "universal_credit"],
         [[row[0], quarter(row[1]), *(number(row[k]) for k in keep)] for row in rows if re.fullmatch(r"20\d\d/\d\d", row[0]) and row[0] >= "2019/20"],
         "tribunals", "Benefit appeals waiting at the end of each quarter", "Great Britain", "June 2019 to September 2026, by quarter", "tribunals.ods")
    lines = [[row[1], *(number(cell.split()[0]) for cell in row[2:6])] for row in ods("tribunals.ods", "Table_T_2") if row[0].startswith("Social Security") and "20" in row[1]]
    save("benefit_appeals_wait", ["quarter", "quarter_wait_at_most", "half_wait_at_most", "three_quarters_wait_at_most", "mean"], lines,
         "tribunals", "Weeks between a benefit appeal and its outcome, for those that ended in the quarter. Some hearings from the Cardiff region are missing", "Great Britain", "July to September, 2025 and 2026", "tribunals.ods")


def plans():
    issued = {}
    with (SOURCES / "ehc_new_plans.csv").open(newline="", encoding="utf-8-sig") as file:
        for row in csv.DictReader(file):
            if row["breakdown_topic"] == "All new EHC plans" and row["setting_type"] == "Total" and row["geographic_level"] in ("National", "Regional"):
                issued[int(row["time_period"]), row["region_name"] or "England"] = int(row["ehc_plan_count"])
    lines = []
    with (SOURCES / "ehc_plans.csv").open(newline="", encoding="utf-8-sig") as file:
        for row in csv.DictReader(file):
            if row["breakdown_topic"] == "All EHC plans" and row["geographic_level"] in ("National", "Regional"):
                year, area = int(row["time_period"]), row["region_name"] or "England"
                lines.append([year, area, issued.pop((year, area)), *(number(row[key]) for key in ("plans_issued_den", "pc_plans_issued_20_weeks_ex", "pc_plans_issued_gt_1_year", "avg_weeks_issue_plan"))])
    assert not issued, issued
    for year in {line[0] for line in lines}:
        england, *regions = sorted((line[2] for line in lines if line[0] == year), reverse=True)
        assert england == sum(regions), year
    save("education_plans", ["year", "area", "plans_issued", "plans_timed", "within_20_weeks_percent", "over_a_year_percent", "average_weeks"], sorted(lines, key=lambda row: (row[1] != "England", row[1], row[0])),
         "ehc", "New education, health and care plans for children with special needs. The law sets 20 weeks. The wait is measured on another count, plans_timed, without the cases that went to mediation or a tribunal. The share within 20 weeks also leaves out the exceptions the law allows, the last two columns keep them", "England, by region", "2019 to 2025, by calendar year", "ehc_plans.csv, ehc_new_plans.csv")


def hospital():
    file = "hospital_england.xlsx"
    rows = readers.xlsx(SOURCES / file, "Full Time Series")
    head = next(row for row in rows if "No. within 18 weeks" in row)
    # The first block of columns covers people still waiting. Later blocks reuse some of its headers.
    columns = [head.index(name) for name in ("Total waiting (mil) with estimates for missing data", "No. within 18 weeks with estimates for missing data", "No. > 18 weeks with estimates for missing data",
                                             "% within 18 weeks with estimates for missing data", "No. > 52 weeks with estimates for missing data", "Median wait (weeks)")]
    lines = []
    for row in rows[rows.index(head) + 1:]:
        if len(row) <= max(columns) or row[columns[0]] in ("", "-"):
            continue
        # Months are stored as dates, except "* Feb-24", which carries a note.
        when = f"{date(1899, 12, 30) + timedelta(int(row[2])):%Y-%m}" if row[2].isdigit() else month(row[2].lstrip("* "))
        waiting, soon, late, share, year, median = (float(row[k]) for k in columns)
        assert abs(soon + late - waiting) < 1 and abs(soon / waiting - share) < 0.0001, row[2]
        lines.append([when, round(waiting), round(soon), round(100 * share, 1), round(year), round(median, 1)])
    assert [line[0] for line in lines] == [f"{2007 + k // 12}-{k % 12 + 1:02d}" for k in range(7, 7 + len(lines))], "a month is missing"
    save("hospital_wait", ["month", "waiting", "within_18_weeks", "within_18_weeks_percent", "over_52_weeks", "median_weeks"], lines,
         "hospital", "Treatments led by a consultant that had not started at the end of the month, by time since the referral. One person can count several times. The standard is 92% within 18 weeks. Includes estimates for hospital trusts that sent no data, except in the median",
         "England", "August 2007 to October 2026, by month", file)


# 3. On hold ------------------------------------------------------------------------------------------------------------

def phone():
    lines = []
    for file, year in (("hmrc_2025_q4.html", 2025), ("hmrc_2026_10.html", 2026)):
        found = readers.tables(SOURCES / file)

        def table(*words):
            matches = [t for t in found if t and all(any(word in cell for cell in t[0]) for word in words)]
            assert len(matches) == 1, (file, words)
            return {row[0]: row[1:] for row in matches[0][1:]}
        waits, volumes = table("Average speed of answer", "Calls waiting more than 10 mins"), table("Calls received (contacts)", "Adviser attempts handled")
        for name, row in waits.items():
            if name not in MONTHS:
                continue
            minutes, seconds = row[1].split(":")
            received, wanted, answered, _, machine, lost = map(number, volumes[name][:6])
            lines.append([f"{year + (MONTHS[name] < 4)}-{MONTHS[name]:02d}", received, wanted, answered, machine, lost, int(minutes) * 60 + int(seconds), number(row[3])])
    save("tax_phone", ["month", "received_millions", "asked_for_adviser_millions", "answered_by_adviser_millions", "answered_by_recording_millions", "not_answered_millions", "average_wait_seconds", "over_10_minutes_percent"], lines,
         "phone", "Calls to the tax office. The wait starts after the recorded menu. The share over ten minutes only counts calls answered by an adviser. Provisional", "United Kingdom", "April 2025 to October 2026, by month", "hmrc_2025_q4.html, hmrc_2026_10.html, hmrc_definitions.html")


# 4. The small print ----------------------------------------------------------------------------------------------------

def passports():
    contacts = {row[0]: row for row in ods("passports.ods", "PCCR_04") if row[1:3] == ["UK", "Standard"]}
    lines = []
    for row in ods("passports.ods", "PCCR_03"):
        if re.fullmatch(r"\d{4} Q[1-4]", row[0]) and row[1:3] == ["UK", "Standard"]:
            total, complete, fast, percent, missing = (number(row[k]) for k in (3, 5, 7, 8, 10))
            # Known gap: in 2026 Q1 the published total is 18,000 below its parts.
            assert total == complete + missing or row[0] == "2026 Q1", row
            assert abs(100 * fast / complete - percent) < 0.06, row
            asked, soon = number(contacts[row[0]][3]), number(contacts[row[0]][4])
            lines.append([row[0], total, complete, fast, percent, missing, total - complete - missing, asked, soon])
    save("passports", ["quarter", "issued", "nothing_missing", "within_3_weeks", "within_3_weeks_percent", "something_missing", "gap_in_published_total", "asked_for_more", "asked_within_3_weeks"], lines,
         "passports", "Standard passports issued, with and without a request for more information. The last two columns count applications first asked for more in the quarter, issued or not", "Applications made in the United Kingdom", "October 2023 to September 2026, by quarter", "passports.ods")


# 5. Unclaimed ----------------------------------------------------------------------------------------------------------

def take_up():
    page = readers.text(SOURCES / "take_up.html")
    page = page[page.index("2. Estimates of non-take-up Expenditure amounts"):] + " " + page
    lines = []
    for name, short, who in (("Pension Credit", "PC", "Pensioners"), ("Housing Benefit (for pensioners)", "HB", "Pensioners"), ("Universal Credit (or equivalent benefits)", "UC", "Working age")):
        entitled = re.escape(short) + (r" \(or equivalent benefits\)" if short == "UC" else "")
        percent = one(rf"(\d+)% of (?:pensioner )?families entitled to (?:{re.escape(name)}|{entitled}) claimed the benefit in FYE 2025", page)
        families = one(rf"up to ([\d.,]+ ?(?:million)?) ?(?:pensioner )?families who were entitled to receive {entitled} did not claim", page).strip()
        families = round(float(families.split()[0]) * 1e6) if "million" in families else number(families)
        amount = one(rf"up to £([\d.]+) billion of available {entitled}(?: \(for pensioners\)| expenditure)? went unclaimed in FYE 2025", page)
        start = page.index(f"families who were entitled to receive {short}")
        average = re.search(r"on average, this amounted to around £([\d,]+) per year", page[start:])[1]
        lines.append([name, who, int(percent), families, float(amount), number(average)])
    save("benefit_take_up", ["benefit", "who", "claimed_percent", "families_not_claiming_at_most", "unclaimed_billion_pounds_at_most", "average_unclaimed_pounds"], lines,
         "take_up", "Families entitled to a benefit who claim it, and what the others leave. Estimates. The Universal Credit measure is new and still in development", "Great Britain", "April 2024 to March 2025", "take_up.html")


# 6. What people say ----------------------------------------------------------------------------------------------------

def surveys():
    benefits = {"Overall": "All", "AA": "Attendance Allowance", "CA": "Carer's Allowance", "DLAc": "Disability Living Allowance for children", "ESA": "Employment and Support Allowance",
                "PC": "Pension Credit", "PIP": "Personal Independence Payment", "SP": "State Pension", "UC": "Universal Credit"}
    questions = {2: "Satisfied with the service", 3: "Services easy to use", 4: "Did not have to explain the same thing again", 5: "Easy to get in touch", 8: "Satisfied with the time to decide",
                 9: "Had no problem", 13: "Treated with respect", 16: "Clear communication", 18: "Trust the department"}
    path = SOURCES / "dwp_survey.html"
    page = path.read_text(encoding="utf-8")
    figures = [int((re.findall(r"Figure (\d+):", page[:found.start()]) or [0])[-1]) for found in re.finditer(r"<table", page)]
    found = dict(zip(figures, readers.tables(path)))
    lines = []
    for k, question in questions.items():
        assert found[k][0] == ["Service", "Percentage"], k
        if k == 2:
            lines.append([question, "All", number(dict(found[1][1:])["Satisfied"])])
        lines += [[question, benefits[short], number(value)] for short, value in found[k][1:]]
    save("benefit_users", ["question", "benefit", "percent"], lines, "dwp_survey", "What 9,781 people in recent contact with the department say, for eight benefits", "Great Britain", "April 2025 to March 2026", "dwp_survey.html")

    page = readers.text(SOURCES / "hmrc_survey.html")
    page = page[page.index("1.1 Headline findings", page.index("Executive summary", page.index("1. Executive summary") + 20)):page.index("1.1.5 Compliance", page.index("1.1.4 Perceptions of HMRC All"))]
    contact = "People in contact with the tax office"
    phrases = [
        ("In contact in the last 12 months", "Everyone", r"\((\d+)%\) had interacted with HMRC"), ("Online only", "Everyone", r"\((\d+)%\) used online channels only"),
        ("Online and by phone", "Everyone", r"(\d+)% used both online and telephone"), ("By phone only", "Everyone", r"(\d+)% used telephone channels only"),
        ("Good experience", contact, r"\((\d+)%\) of Individuals who had an interaction with HMRC reported a positive"), ("Bad experience", contact, r"while (\d+)% gave a negative rating"),
        ("Good experience", "Online only", r"positive experience \((\d+)%\)"), ("Good experience", "Online and by phone", r"both telephone and online channels \((\d+)%\)"),
        ("Information easy to find", contact, r"ease of finding information \((\d+)%\)"), ("Clear steps", contact, r"clarity of steps needed to be taken \((\d+)%\)"),
        ("Acceptable time", contact, r"time taken to reach the end result \((\d+)%\)"), ("Issue resolved", contact, r"resolving queries or issues \((\d+)%\)"),
        ("Treated fairly", contact, r"(\d+)% agreed HMRC treated them fairly"), ("Trust the tax office", "Everyone", r"(\d+)% agreed they trusted HMRC")]
    save("tax_users", ["measure", "who", "percent"], [[measure, who, int(one(pattern, page))] for measure, who, pattern in phrases],
         "tax_survey", "What 2,755 people say about the tax office. A mark of 4 or 5 out of 5 counts as good", "United Kingdom", "September to November 2025", "hmrc_survey.html")


# 7. Complaints ---------------------------------------------------------------------------------------------------------

def complaints():
    def sheet(file):
        rows = [[cell for cell in row if cell != ""] for row in readers.xlsx(SOURCES / file, "Data")]
        start = next(k for k, row in enumerate(rows) if row and row[0].startswith("Authority"))
        return rows[start], [row for row in rows[start + 1:] if len(row) > 5]

    head, rows = sheet("ombudsman_received.xlsx")
    councils, total = [row for row in rows if row[0] != "Totals"], next(row for row in rows if row[0] == "Totals")
    for k in range(1, 10):
        assert sum(int(row[k]) for row in councils) == int(total[k]), head[k]
    save("complaints_by_subject", ["subject", "complaints"], sorted(([head[k], int(total[k])] for k in range(1, 10)), key=lambda row: -row[1]),
         "ombudsman", "Complaints and enquiries received by the ombudsman, by subject. Received is not upheld", "England", "April 2025 to March 2026", "ombudsman_received.xlsx")
    save("complaints_by_council", ["council", "subject", "complaints"], [[row[0], head[k], "" if 0 < int(row[k]) < SMALLEST else int(row[k])] for row in councils for k in range(1, 10)],
         "ombudsman", "The same complaints, by council. Blank from 1 to 4", "England, by council", "April 2025 to March 2026", "ombudsman_received.xlsx")
    head, rows = sheet("ombudsman_decided.xlsx")
    total = next(row for row in rows if row[0] == "Totals")
    save("complaints_by_outcome", ["outcome", "complaints"], [[head[k], int(total[k])] for k in range(1, 7)],
         "ombudsman", "What became of the complaints decided in the year", "England", "April 2025 to March 2026", "ombudsman_decided.xlsx")


def remedies():
    """Counted from the public summaries, which stay out of this repository. The method note says how. Kept by hand and only checked here."""
    with (DATA / "ombudsman_housing_remedies.csv").open(newline="") as file:
        head, *rows = csv.reader(file)
    rows = [[row[0], *map(int, row[1:])] for row in rows]
    assert all(decisions <= described <= upheld for _, decisions, described, upheld in rows)
    save("ombudsman_housing_remedies", head, rows, "decisions", "What councils agreed to do in upheld housing decisions, when the summary says it. One decision can count in several rows",
         "England", "Decisions dated 2 January to 2 November 2026", "summaries read on the website")


def attack():
    """Read in the update history of the department's notice on GOV.UK. Kept by hand and only checked here."""
    with (DATA / "dwp_online_services.csv").open(newline="") as file:
        head, *rows = csv.reader(file)
    rows = [[*row[:3], int(row[3])] for row in rows]
    assert all((date.fromisoformat(back) - date.fromisoformat(off)).days == days for _, off, back, days in rows)
    save("dwp_online_services", head, rows, "attack", "Online services of the Department for Work and Pensions after the attack: when they went offline, and when the department said they were back",
         "Great Britain", "26 November to 18 December 2026", "notice read on the website")


def shared():
    """`mapping.csv` links the categories to the needs of `ontology/needs.csv`. It is written by hand and only described here."""
    with (DATA / "mapping.csv").open(newline="") as file:
        rows = [["source", "category", "need"]] + [row for row in csv.reader(file)][1:]
    written.append(("mapping", None, "Each source's categories, linked to the shared needs", "", "", "", [(name, "string") for name in rows[0]]))
    columns = ["table", "publisher", "area", "period", "licence", "file", "link"]
    with (DATA / "sources.csv").open("w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(columns)
        for name, publisher, _, area, period, file, _ in written:
            if publisher:
                who, licence, link = PUBLISHERS[publisher]
                writer.writerow([name, who, area, period, licence, file, link])
    written.insert(0, ("sources", None, "Where each table comes from, with its area, period and licence", "", "", "", [(name, "string") for name in columns]))
    package = {"name": "datapoints-uk-2026", "title": "Data Points, United Kingdom 2026", "homepage": "https://www.bayesimpact.org/datapoints/uk/2026", "resources": [
        {"name": name, "path": f"data/{name}.csv", "description": ". ".join(part for part in (description, area, period) if part),
         "schema": {"fields": [{"name": column, "type": kind} for column, kind in fields]}} for name, _, description, area, period, _, fields in written]}
    (EDITION / "datapackage.json").write_text(json.dumps(package, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    DATA.mkdir(exist_ok=True)
    for step in (homelessness, disability, appeals, plans, hospital, phone, passports, take_up, surveys, complaints, remedies, attack, shared):
        step()
