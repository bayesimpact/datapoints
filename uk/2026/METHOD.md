# Method

All the figures come from files and pages published by public bodies, read on 27 and 28 December 2026. Nothing was asked of anyone, and nothing comes from an account. The list, with area, period, licence and link, is in [`data/sources.csv`](data/sources.csv). The scripts in [`scripts`](scripts) download the files and rebuild every table. They stop if a part no longer matches its total.

## A home

The ministry's live tables cover England. Each quarter counts the households living in temporary accommodation on its last day, and the children living with them.

- June 2026 is provisional. It includes an estimate for councils that did not report. Eleven councils have no figure of their own.
- The series of children starts in June 2004.
- Reasons are those of the 80,600 households owed help from April to June 2026. "Owed help" groups people at risk of losing their home and people who have already lost it.
- The rate per 1,000 households is the ministry's. London's 21.2 means one household in 47.
- For a single council, counts from 1 to 4 are left blank, here and in the complaints. Rates are kept as published, and left blank with the count.

### The map

England is drawn as a grid of dots, one every 5.4 kilometres, and each dot belongs to the council that covers its centre. A wide council has more dots than a small one, whatever its population. London is drawn a second time on a finer grid, one dot every 1.5 kilometres.

- The size and the colour of a dot follow the ministry's rate: households in temporary accommodation per 1,000 households, on 30 June 2026.
- "One household in 16" is 1,000 divided by Newham's rate, 61.5, and rounded. England's rate is 5.5.
- Twelve of the 296 councils have no figure on the map. Eleven did not report, and North East Derbyshire has fewer than five households.
- Boundaries: Office for National Statistics, local authority districts, May 2026, ultra generalised, under the Open Government Licence v3.0. Contains OS data © Crown copyright and database right 2026.
- The dots are computed by `scripts/uk-map.py`, in the repository of the website.

### The other nations

| Nation | Children | Date | Who is counted |
|---|---|---|---|
| England | 178,690 | June 2026 | dependent children |
| Scotland | 10,715 | March 2026 | children in the household |
| Northern Ireland | 4,808 | October 2026 | under 18 |
| Wales | 2,179 | September 2026 | under 16 |

The laws, the ages and the kinds of housing counted differ. These figures describe each nation. They do not compare them.

## The wait

### Personal Independence Payment

The wait is the median for new claims decided in the month, from registration to decision, in England and Wales. Weeks are rounded by the department.

- Each step has its own median. They do not add up to the whole.
- Claims made under the rules for terminal illness are left out.
- A blank means fewer than 50 claims in the month.
- The series starts in 2013. The longest wait is 42 weeks, in July 2014, when the benefit was new. Since 2019, it is 26 weeks, in August 2021.

### Adult Disability Payment

Scotland now has its own benefit. Its wait is counted in working days and starts when the second part of the form arrives. It cannot be set beside the English and Welsh one. The first months cover few decisions.

### Plans for children with special needs

A council in England has 20 weeks to issue a new education, health and care plan.

- **How many plans.** 110,708 new plans in 2025 and 53,899 in 2019, from the ministry's table of [new plans issued during the calendar year](https://explore-education-statistics.service.gov.uk/find-statistics/education-health-and-care-plans/2026).
- **How long they take.** The ministry measures the wait on another count, 102,203 plans in 2025. It goes by the date of the assessment's outcome, not the start of the plan, and leaves out the cases that went to mediation or a tribunal.
- The share within 20 weeks also leaves out the exceptions the law allows. That makes 95,411 plans in 2025, and 46.1% of them were on time. The average and the share over a year keep the exceptions.
- Until 28 December 2026, we gave the plans with a measured wait as if they were all the new plans.

### Hospital treatment

NHS England counts the treatments led by a consultant that had not started at the end of each month. The clock starts with the referral, often by a family doctor. The standard is 92% within 18 weeks.

- The unit is a treatment that has yet to start. One person can wait for several. NHS England estimates that the 7.4 million of October 2026 concern about 6.3 million people.
- Seven trusts sent no data for October 2026. The counts and the shares include NHS England's estimates for them. The median leaves them out.
- Since February 2024, community services should no longer be counted. The series is not quite the same before and after.
- England only. Each nation has its own targets and its own way of counting, so the figures cannot be set beside those of Scotland, Wales or Northern Ireland.
- The Northern Ireland statistics are still in development and may count some patients twice.
- NHS England's website turns programs away. The file was downloaded by hand.

## On hold

The tax office's share over ten minutes has a precise [definition](https://www.gov.uk/government/publications/hmrc-performance-update-july-to-september-2026/definitions-for-metrics-used-in-the-performance-report): calls handled by an adviser that had waited more than ten minutes in the queue.

- The wait starts after the recorded menu.
- Calls answered by a recording, and people who hung up, are not counted.
- In June 2026 the share is 50.0%. That is about 0.72 million calls, or 30% of the 2.39 million received.
- October 2026 is the last month published: 45.9%, after 36.3% in September.

### Calls to the tax office since 2021

- Before April 2021 the reports did not count every helpline, so the series starts there.
- January is the busiest month of 2023, 2024 and 2025, and of 2026 up to October. In 2022 it was May.
- Online tax returns are due on 31 January. The reports do not say why people call.
- From April 2025 the figures come from another report, which rounds them to the thousand.

## The small print

HM Passport Office counts standard applications made in the United Kingdom, in three weeks at most, with two days allowed for delivery. Time spent waiting for an interview is left out.

- 99.7% applies when nothing is missing. One application in five has something missing.
- For these, the published standard is to ask within three weeks, which happens 99.5% of the time. The file does not say when the passport then arrives.
- In the first quarter of 2026, the published total is 18,000 below its two parts. We keep it as published, and the table shows the gap.
- The file only carries a Crown copyright notice. The page that publishes it places its content under the Open Government Licence v3.0.

## The November attack

On 26 November 2026, the Department for Work and Pensions found suspicious activity in its systems and took some of its online services offline. [`dwp_online_services`](data/dwp_online_services.csv) gives the day the department said each service was back, in the updates of [its notice](https://www.gov.uk/government/news/temporary-disruption-to-some-dwp-online-services).

- Days are counted from 26 November to that announcement. Access could be partial before or after.
- The notice names these five services one by one. It does not list every service that closed.
- On 18 December, the department says there is no evidence that customer data or passwords were accessed. The attacker reached some of its "back-end digital credentials". The investigation is still open.
- It has seen no sign that late payments are linked to the attack.
- Self-employed people on Universal Credit had to report their income at a jobcentre or by phone, says a [written answer of 7 December](https://questions-statements.parliament.uk/written-questions/detail/2026-12-01/48246).
- 8.4 million people were on Universal Credit in Great Britain in August 2026. We found no figure on how many tried to sign in during these six days.

### When your details are in someone else's hands

Three cases stand beside the attack. No source links them to it.

- **Tax accounts.** The National Audit Office, in [HMRC's annual report for 2024-25](https://assets.publishing.service.gov.uk/media/687e5d318adf4250705c96d8/HMRC_annual_report_and_accounts_2024_to_2025.pdf) (paragraph 1.22), gives around 100,000 accounts and around £49 million claimed. HMRC noticed the fraud in December 2023 and published it in June 2025, with a first figure of £47 million. It says no customer lost money. In 2025-26, it puts the loss from fraudulent PAYE repayment claims at [£8 million](https://www.gov.uk/government/publications/hmrc-annual-report-and-accounts-2025-to-2026), which is not the same measure.
- **A copied number plate.** [Decision 22 007 269](https://www.lgo.org.uk/decisions/transport-and-highways/parking-and-other-penalties/22-007-269) of the Local Government and Social Care Ombudsman, about Birmingham City Council. Eleven notices were issued between June and August 2021. One was cancelled on appeal and the others in August 2022.
- **An email to a stranger.** Customer D, in the 2025-26 report of the Independent Case Examiner.

We found no public first-person account of a benefits or tax account taken over, so the page tells none.

## Unclaimed

Take-up compares a household survey with the department's files. These are estimates with a range, and the page gives the top of it. Around £2,500 a year is the department's own average for each family that is entitled to Pension Credit and does not claim it. The Universal Credit measure is still in development. Northern Ireland is not covered.

## What people ask

This chapter counts situations in 1,142 posts from one public online group about benefits, written from June to December 2026. 707 of them are from December. We do not name the group.

- Each post is encrypted before it is saved. A program hides links, emails and numbers. A name can remain, so these posts are still personal data.
- Once masked, they are read by two models: Mistral 5 Flash, from Mistral, and Claude Opus 5.6, from Anthropic.
- They are neither published nor quoted.
- We keep them until the 2027 edition is published, to compare the two years. We will then delete them.

How the count was made:

- Claude Opus 5.6 read 300 posts and proposed fourteen situations, each with a definition.
- Mistral 5 Flash tested each situation on all the posts, twice. Nine situations had at least 30 posts.
- Claude Opus 5.6 then read 547 posts without seeing those answers: the 447 counted in one of the nine situations, and 100 where Mistral saw none.
- A post counts when all three readings agree. Claude Opus 5.6 confirmed 400 matches out of 497, or 80%. In the 100 other posts it found none of the nine situations.
- 378 posts are in at least one of the nine. A post can be in several.

234 posts mention a disability benefit, and 108 of these also mention Universal Credit. Mistral 5 Flash read all of them twice. Claude Opus 5.6 read 117 of the 234 again and agreed each time.

No person has reviewed these counts. People mostly write in this group when they have a problem, so the counts do not say how many people in the United Kingdom live these situations.

## What people say

- **Benefits.** 9,781 surveys with people who had been in touch with the department between April 2025 and March 2026. People who never got through are not in it.
- **Taxes.** 2,755 people, from September to November 2025.
- The questions differ. We do not rank one survey against the other.

## Complaints

The Independent Case Examiner looks at complaints about the Department for Work and Pensions. These people have already been through the department's own complaints process. The results do not speak for everyone who claims a benefit.

The Local Government and Social Care Ombudsman publishes one row per complaint, without names. We only keep totals.

- 27,625 complaints and enquiries were received in 2025-26, and 22,006 decided. They are not the same ones.
- "Upheld" means the ombudsman found a fault. Most cases end before that, often because the council has not had its say yet.
- England only. Scotland, Wales and Northern Ireland each have their own ombudsman.

### What a council agrees to do

The ombudsman publishes a summary of each decision. We read the 561 housing decisions of 2026 that found a fault, published by 27 December. The last one is dated 2 November, so the year is not complete.

- 424 summaries describe the remedy. The others only say that it is suitable. Shares are out of these 424.
- One decision can count in several rows. Some councils had acted before the ombudsman asked.
- Apologies, payments and changes in how the council works are found by words. Claude Opus 5.6 then read 40 summaries without seeing the result. All 25 apologies and all 27 payments had been found, two of the payments after a correction that this reading prompted. So had 11 of the 12 changes.
- Words were not enough for the last row. The same model read every case that could belong there. It keeps 80 and sets aside 18 that the summary leaves unclear. With them, the share would go from 19% to 23% at most.
- No person has reviewed this count.
- These are people who went as far as the ombudsman, and won. They do not stand for everyone in the same situation.
- The summaries are not republished here. They can be read on [the ombudsman's website](https://www.lgo.org.uk/Decisions).

## After a refusal

Someone refused a benefit first asks the department to look again. Then they can go to a tribunal.

- The share of decisions changed covers appeals decided at a hearing, in Great Britain. Appeals withdrawn, or settled before the hearing, are not in it.
- People who appeal are not all the people refused.
- [`pip_after_decision`](data/pip_after_decision.csv) copies table 5A (ii) of the Personal Independence Payment statistics: first decisions after an assessment, the reconsiderations that followed, then the appeals. It covers England and Wales. Counts are rounded to 10 by the department.
- Its period is written in two ways. The bulletin says July 2021 to June 2026. The header of the table says 1 April 2021 to 30 June 2026. We keep July 2021: the quarters of table 5D (ii) add up to 1,749,480 refusals from July 2021, against 1,749,470 in the table, and to 1,797,050 from April 2021.
- In that table, "lapsed" means the department changed the decision before the hearing. "Overturned" means the tribunal changed it in favour of the person, "upheld" that it kept it.
- A decision can change at the reconsideration, then again at the tribunal. The two counts do not add up. Recent decisions can still be contested.
- In that table, 64% of the refusals heard by a tribunal are changed. The 67% in `benefit_appeals` is another measure: all the appeals on this benefit heard from July to September 2026, in Great Britain, whatever the first decision.
- `benefit_appeals_open` gives the number waiting at the end of each quarter, and `benefit_appeals_wait` the mean and median wait. In January 2026, the ministry found a data quality issue: the number waiting may be about 5,000 too high. It is still looking into it.
- The wait at the tribunal leaves out some cases heard in the Cardiff region.

## The accounts

The accounts on the page come from public documents: decisions and reports by ombudsmen and examiners, evidence to Parliament, and reports by charities. Each one is linked. We reworded and shortened them. Only words in quotation marks are quoted. They show one experience each, sometimes from an earlier year, and say nothing about how common it is.

## What we left out

- Figures from charities, when their terms ask for an agreement we do not have.
- What people search for. No public body publishes it as an open table.
- Any account that is not already public.
