---
title: "Sanctions Name Screening Match Scoring: Parameter Schedule"
id: sanctions-name-matching-parameters
division: compliance
classification: "confidential:compliance"
doc_type: parameter-schedule
owner: "Chief Compliance Officer"
version: "3.0"
effective: 2026-07-01
review: 2027-07-01
summary: "Current similarity weights, identifier adjustments, alert thresholds by list and channel, auto-close rules and tuning requirements for client sanctions screening in Breakwater."
systems: [breakwater]
refers_to: [sanctions-name-matching]
related: [sanctions-name-matching, aml-atf-policy-limits-schedule, aml-committee-minutes-2026-05, sop-listed-person-property]
---

# Sanctions Name Screening Match Scoring: Parameter Schedule

## Purpose

This schedule holds the calibrated values that Breakwater reads when it screens clients, beneficial owners and related parties against sanctions and listed-person lists, under the *Sanctions Name Screening Match Scoring* methodology. It is confidential because publishing the thresholds would help a listed party choose a name that scores just below them. Real-time payment screening uses the same 0 to 100 score but its thresholds are held by Payments in the *Sanctions Screening Tuning* schedule and are not repeated here. The AML/ATF Oversight Committee approved this schedule.

## Scoring parameters

| Parameter | Current value | Previous value |
|---|---|---|
| Jaro-Winkler weight (w_JW) | 0.65 | 0.60 |
| Edit-distance weight (w_L) | 0.35 | 0.40 |
| Phonetic bonus, all aligned tokens match | +3 points | +2 |
| Date of birth, exact match | +9 points | +8 |
| Date of birth, year only matches | +4 points | +4 |
| Date of birth, years differ by 3 or more | −15 points | −10 for 2 or more |
| Country matches | +5 points | +4 |
| Country conflicts | −7 points | −6 |
| Unique identifier matches | Score set to 100 | Score set to 100 |

## Alert thresholds by list and channel

An alert is raised when the final score is at or above the threshold. A score at or above the threshold plus 10 goes straight to Level 2 review.

| List | At onboarding | Daily re-screening of the client base | Beneficial owners and related parties |
|---|---|---|---|
| Canadian autonomous sanctions (SEMA, JVCFOA) | 78 | 81 | 80 |
| Criminal Code listed entities and UN lists | 76 | 79 | 78 |
| Supplementary lists (OFAC, UK and EU) by policy | 83 | 86 | 85 |
| Internal watch list | 74 | 77 | 76 |

## Auto-close rules and tuning

| Rule | Current value | Previous value |
|---|---|---|
| Auto-close: years of birth differ by 3 or more and name score is below | 92 | 90 |
| Good-guy list entry validity | 270 days, or until the list entry or client identifiers change | 365 days |
| Known-name test set size | 1,800 names | 1,200 |
| Required detection of the test set at the alert threshold | At least 99.2% | 98.5% |
| Near-miss sample: scores from threshold minus 8 up to the threshold | 2.5% sampled each quarter | 2% |
| Full re-tuning | Every 12 months | Every 12 months |

## Rationale

The Jaro-Winkler weight rose after testing found that transliterated names were over-penalised by edit distance alone. The date of birth penalty was strengthened so that fewer clearly different people reach analysts, with the auto-close limited to names below 92 so that a near-identical name always gets a person's decision. Supplementary lists carry higher thresholds because their entries are not binding in Canada and the false positive rate is higher. The good-guy validity period was shortened so that stale clearances do not outlive a change in a client's profile.

## Review triggers

The schedule is reviewed in the annual re-tuning, and reopened when the test set detection falls below the required level, when a list publisher changes its name format, when a near-miss sample finds a true match, or when analyst workload from false positives exceeds the capacity plan for two months.

## Worked example

Current values. A client entity "Kaspian Embers Trading" is screened at onboarding against the Canadian autonomous list entry "Caspian Ember Trading", and the registered country matches.

1. Token similarities: KASPIAN and CASPIAN give 0.65 × 0.9048 + 0.35 × 0.8571 = 0.8881; EMBERS and EMBER give 0.65 × 0.9667 + 0.35 × 0.8333 = 0.9200; TRADING gives 1.0.
2. S_name = 100 × (7 × 0.8881 + 6 × 0.9200 + 7 × 1.0) / 20 = 93.7.
3. KASPIAN and CASPIAN have different phonetic codes (K215 and C215), so there is no phonetic bonus. A country match adds 5, so Final = 98.7.
4. The onboarding threshold for the Canadian list is 78 and the Level 2 margin makes it 88, so the alert goes to Level 2 review.

For an individual, a name score of 72.5 with an exact date of birth (+9) and a matching country (+5) gives 86.5. This is above 78 and below 88, so it is a Level 1 alert.
