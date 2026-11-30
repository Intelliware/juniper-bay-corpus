---
title: "Sanctions Name Screening Match Scoring"
id: sanctions-name-matching
division: compliance
classification: internal
doc_type: calculation-methodology
owner: "Chief Compliance Officer"
version: "3.0"
effective: 2026-07-01
review: 2027-07-01
summary: "How Breakwater scores the similarity between a client or counterparty name and a sanctions list entry using edit distance, phonetic codes and token reordering, how secondary identifiers adjust the score, and how the matching is tuned and tested."
systems: [breakwater]
policies: [aml-atf-policy]
refers_to: [sanctions-name-matching-parameters]
related: [sop-listed-person-property, aml-atf-policy, sema-compliance-mapping, breakwater-system-overview, aml-customer-risk-rating]
---

# Sanctions Name Screening Match Scoring

## Purpose and scope

This methodology explains how Breakwater decides whether a name being screened is close enough to an entry on a sanctions or listed-person list to need a human decision. It applies to the screening of clients at onboarding, the periodic re-screening of the whole client base, and screening of beneficial owners and related parties. Payment screening in Juniper Bay Payments uses the same score on a 0 to 100 scale but is tuned by the Payments team under its own schedule; this document describes the shared scoring. The Chief Compliance Officer owns the method, and Sanctions and Payments Compliance and the Financial Intelligence Unit work the alerts.

## Formula

```text
Step 1  Normalize:        upper case, remove accents, titles, punctuation and corporate suffixes (LTD, INC, CO and similar); split into tokens
Step 2  Token similarity: for each pair of tokens (a, b):  sim(a, b) = w_JW × JaroWinkler(a, b) + w_L × ( 1 − EditDistance(a, b) / max(len a, len b) )
Step 3  Token alignment:  match each token of the screened name to a distinct token of the list name in the order that maximises the total
                          (tokens may be in any order, so "FAMILY GIVEN" and "GIVEN FAMILY" align)
Step 4  Name score:       S_name = 100 × Σ ( sim × max(len a, len b) ) / Σ max(len a, len b)         (length-weighted mean over the aligned pairs)
Step 5  Phonetic bonus:   + P if every aligned pair has the same phonetic code (for example Soundex); the bonus is not added if it would exceed 100
Step 6  Identifiers:      Final = clamp( S_name + P + DOB adjustment + country adjustment , 0, 100 )
                          A matching unique identifier (passport or registration number) sets Final to 100
Step 7  Decision:         Final ≥ threshold for the list and channel → alert; otherwise no alert
```

Jaro-Winkler rewards a shared start of the name with a prefix scale of 0.1 on up to four characters. Edit distance counts insertions, deletions and substitutions. Transliteration variants are handled by loading the variants of a listed name as additional list names.

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| w_JW, w_L | Weights for Jaro-Winkler and edit distance similarity | Decimal | Schedule |
| S_name | Name score | 0 to 100 | Breakwater |
| P | Phonetic bonus | Points | Schedule |
| DOB adjustment | Points for exact, year-only or inconsistent date of birth | Points | Schedule |
| Country adjustment | Points for matching or conflicting country | Points | Schedule |
| Threshold | Alert threshold for the list and channel | 0 to 100 | Schedule |

## Conventions

- Names are screened in the original script and in transliterated form. Names shorter than a minimum length are matched exactly, and very common single tokens are not alerted on alone.
- The list update is applied as soon as it is published, and a change to a list triggers a re-screen of the client base. Timing is in the sanctions procedures.
- Date of birth is compared by day, month and year. A day and month that are transposed counts as year-only. An unknown date of birth makes no adjustment.
- Good-guy list entries record a previously cleared match of the same client against the same list entry. A good-guy entry expires when the list entry changes, when the client's name or identifiers change, or at the end of its validity period.
- The score is rounded to one decimal before it is compared with the threshold. Ties go to the alert.
- A confirmed match is never decided by the relationship owner. It is escalated to Sanctions and Payments Compliance, and the freezing and reporting steps in *Terrorist and Listed Person Property Freezing* apply.

## Worked example

Illustrative values, not current parameters. Illustrative weights: w_JW 0.6 and w_L 0.4.

A client entity "Caspian Embers Trading Co." is screened against a listed entity "Caspian Ember Trading".

1. After normalization the tokens are CASPIAN, EMBERS, TRADING against CASPIAN, EMBER, TRADING. CASPIAN and TRADING score 1.0 each. For EMBERS and EMBER, Jaro-Winkler is 0.9667 and the edit distance is 1, so the edit similarity is 1 − 1/6 = 0.8333, and sim = 0.6 × 0.9667 + 0.4 × 0.8333 = 0.9133.
2. Weighted by token length (7, 6, 7): S_name = 100 × (7 × 1 + 6 × 0.9133 + 7 × 1) / 20 = 97.4. If the client name were "Embers Caspian Trading", the alignment is found by reordering and gives the same 97.4.
3. All aligned pairs share a phonetic code (EMBERS and EMBER both E516), so with an illustrative bonus of 2.0 the final score is 99.4. With an illustrative threshold of 80 this is an alert.

A different client "Caspian Harbour Trading" aligns HARBOUR with EMBER (sim 0.3514). S_name = 78.4. If the registered country conflicts with the listed country and the illustrative adjustment is −6, the final score is 72.4, below 80, so there is no alert.

For an individual, take a name score of 83.0. An exact date of birth match adds an illustrative 8 and a matching country adds 4: Final = 95.0. If instead the years of birth differ by 4, an illustrative rule of 2 or more years closes the alert automatically with the reason recorded.

## Parameters

The calibrated parameters are the similarity weights, the phonetic and identifier adjustments, the alert thresholds by list and channel, the escalation margin to Level 2, the auto-close rules, the good-guy validity period, and the tuning and testing requirements. Current values are in the *Sanctions Name Screening Match Scoring: Parameter Schedule*. Real-time payment screening scores are held by Payments in its own schedule and are not repeated.

## Controls and governance

The Chief Compliance Officer owns the method and the AML/ATF Oversight Committee approves changes. Changes are tested before release against a known-name test set that contains true list names with spelling, order and transliteration variations, and against a sample of cleared historical alerts. Breakwater is tested after each change for completeness and detection. Cleared and auto-closed alerts are re-reviewed on a sample basis. Independent testing covers the method as part of the effectiveness review every two years. Model Risk Management validates the scoring under the *Model Risk Management Policy*.

## Regulatory basis

Canada's sanctions laws, including the Special Economic Measures Act, the Justice for Victims of Corrupt Foreign Officials Act and the Criminal Code listing regime, prohibit dealing with listed persons and require disclosure and reporting. The Proceeds of Crime (Money Laundering) and Terrorist Financing Act also requires reports about listed person property. This document is not legal or regulatory guidance.

## Related documents

*Terrorist and Listed Person Property Freezing*, *Enterprise AML/ATF and Sanctions Policy*, *Breakwater System Overview*, *AML Client Risk Rating*.
