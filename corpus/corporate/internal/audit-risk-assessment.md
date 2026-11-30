---
title: "Internal Audit Universe Risk Assessment"
id: audit-risk-assessment
division: corporate
classification: internal
doc_type: calculation-methodology
owner: "Chief Auditor"
version: "3.1"
effective: 2026-02-01
review: 2027-02-01
summary: "How Internal Audit scores each auditable entity on inherent risk and control environment, converts the score into an audit frequency, measures coverage of the audit universe and rates issue severity."
systems: [audit-mgmt]
policies: [internal-audit-charter]
refers_to: [audit-risk-assessment-parameters]
related: [internal-audit-charter, audit-committee-terms-of-reference, corporate-internal-audit-procedure, sop-audit-issue-validation, audit-mgmt-system-overview]
---

# Internal Audit Universe Risk Assessment

## Purpose and scope

This methodology explains how Internal Audit ranks the auditable entities in the audit universe and decides how often each is audited. An auditable entity is a business process, product, system, legal entity or function that can be examined on its own. The method applies to the whole universe held in Logbook, and the Chief Auditor uses it to build the annual audit plan that the Audit Committee of the Board approves under the *Internal Audit Charter*. It also defines how issues found in audits are rated.

## Formula

Step 1. Inherent risk score, from six factors each scored from 1 (low) to 5 (high):

```text
Inherent score = Σ over factors (Factor weight × Factor score)
```

The factors are financial materiality, regulatory exposure, process complexity, rate of change, fraud and misconduct susceptibility and technology dependency.

Step 2. Residual score, reflecting the control environment:

```text
Residual score = min(5, Inherent score × Control factor)
```

The control factor comes from the entity's control environment rating at its most recent audit or assurance review.

Step 3. Audit frequency:

```text
Audit cycle (months) = Cycle for the band in which the residual score falls
Next audit due = Date of last audit + Audit cycle
```

Step 4. Coverage:

```text
Coverage = Entities audited in the plan year ÷ Entities due for audit in the plan year
```

Step 5. Issue severity:

```text
Severity score = Impact score × Likelihood score
```

Impact and likelihood are each scored from 1 to 5, and the product, from 1 to 25, is mapped to high, medium or low.

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Factor score | Chief Auditor's team's judgement on each factor, with evidence from risk data, finance data and regulatory records | 1 to 5 | Logbook entity record |
| Factor weight | Importance of each factor in the score | percent | Parameter schedule |
| Control factor | Multiplier tied to the control environment rating (effective, needs improvement, ineffective or not yet rated) | ratio | Parameter schedule |
| Audit cycle | Maximum time between audits for a band | months | Parameter schedule |
| Impact, likelihood | Scores for an issue's effect and probability of harm | 1 to 5 | Audit workpapers |

## Conventions

- Scores are refreshed every year in the planning cycle, and also when a trigger event occurs, such as an acquisition, a major system change, a loss event or a regulatory finding.
- Scores are shown to two decimals; residual scores are rounded half up. An entity on a band boundary falls in the higher-risk band.
- Entities are scored by two members of the team separately, and differences of two or more points on any factor are discussed with the Chief Auditor before the score is final.
- The audit cycle is a maximum. The Chief Auditor may bring an audit forward, and records the reason in Logbook.
- Entities that have never been audited get the control factor for "not yet rated" until the first review.
- Coverage counts an entity as audited when the final report is issued in the plan year, in line with the fiscal year ending 31 October.
- Combined assurance work done by other lines of defence can count towards coverage only where the Chief Auditor has placed reliance on it in writing.

## Worked example

Illustrative values, not current parameters. The illustrative weights are financial materiality 25 percent, regulatory exposure 20, process complexity 15, rate of change 15, fraud susceptibility 10 and technology dependency 15. The illustrative bands are 12 months at 4.00 or above, 18 months from 3.00, 24 months from 2.00 and 36 months below 2.00. An entity with a "needs improvement" control rating has an illustrative control factor of 1.05.

1. The entity scores 4, 5, 3, 3, 2 and 4 on the factors in order.
2. Inherent score = 0.25 × 4 + 0.20 × 5 + 0.15 × 3 + 0.15 × 3 + 0.10 × 2 + 0.15 × 4 = 1.00 + 1.00 + 0.45 + 0.45 + 0.20 + 0.60 = 3.70.
3. Residual score = 3.70 × 1.05 = 3.885, which rounds to 3.89.
4. The residual score is in the 18-month band. If the last audit was issued on 15 June 2025, the next is due by 15 December 2026.
5. If 46 of the 50 entities due in the plan year were audited, coverage is 92 percent.
6. An issue with impact 4 and likelihood 3 has a severity score of 12.

## Parameters

The calibrated parameters are the factor weights, the control factors, the audit cycle for each band and its score limits, the coverage target and the severity bands. Current values are in the *Internal Audit Universe Risk Assessment: Parameter Schedule*.

## Controls and governance

- The Chief Auditor owns the method. Material changes to weights or bands go to the Audit Committee of the Board for approval.
- Logbook locks the factor scores after the Chief Auditor signs off the plan, and keeps a history of every change.
- Quality assurance within Internal Audit re-performs the scoring of a sample of entities each year.
- An external assessment of Internal Audit's methods takes place at least once every five years, as the Charter requires.
- Issue ratings are validated by the *Audit Issue Validation* procedure before they are reported.

## Regulatory basis

OSFI's Corporate Governance Guideline expects an independent internal audit function with a risk-based plan approved by the Audit Committee. The Institute of Internal Auditors' standards expect the plan to be based on a documented risk assessment, refreshed at least annually.

## Related documents

*Internal Audit Charter*; *Audit Committee of the Board: Terms of Reference*; *Audit Engagement Fieldwork, Reporting and Closure Procedure*; *Audit Issue Validation* procedure; *Logbook System Overview*.
