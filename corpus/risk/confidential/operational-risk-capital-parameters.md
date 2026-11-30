---
title: "Operational Risk Capital: Standardized Approach: Parameter Schedule"
id: operational-risk-capital-parameters
division: risk
classification: "confidential:risk"
doc_type: parameter-schedule
owner: "Head of Operational Risk"
version: "2.2"
effective: 2026-02-02
review: 2027-02-02
summary: "Current internal operational risk capital buffer, loss capture threshold and multiplier early warning, with a worked example."
systems: [oprisk-grc, capital-calc]
refers_to: [operational-risk-capital]
related: [operational-risk-capital, operational-risk-framework-limits-schedule, risk-appetite-framework-limits-schedule, orc-minutes-2026-01]
---

# Operational Risk Capital: Standardized Approach: Parameter Schedule

## Purpose

This schedule holds the calibrated values behind the *Operational Risk Capital: Standardized Approach* methodology. It is confidential because the internal buffer shows how much capital the bank holds above the regulatory requirement for operational risk. The regulatory coefficients, thresholds and loss window are set by OSFI and are not repeated. The Board tolerance and management limits for operational losses, and the event reporting thresholds, are in the *Risk Appetite Framework: Limits and Delegated Authorities Schedule* and the *Operational Risk Management Framework: Limits and Delegated Authorities Schedule*.

## Parameters

| Parameter | Current value | Previous value | Effective | Approved by |
|---|---|---|---|---|
| Internal operational risk capital buffer | 9.5% above regulatory ORC | 7.0% | 2026-02-02 | Enterprise Risk Committee |
| Internal loss capture threshold | CAD 7,500 net loss | CAD 10,000 | 2026-02-02 | Operational Risk Committee |
| ILM early warning | ILM above 0.95 | ILM above 1.00 | 2026-02-02 | Operational Risk Committee |
| Loss data completeness check, quarterly reconciliation difference | Within 1.2% of Ledgerline | 2.0% | 2026-02-02 | Operational Risk Committee |

## Rationale

- The buffer rose after the FY2025 scenario analysis found two severe but plausible cyber and third-party scenarios whose modelled losses exceeded the loss component. The Enterprise Risk Committee sized the buffer to cover the difference at the median of the two scenarios.
- The loss capture threshold fell so that more near-miss and small fraud events are available for the loss component and the scenario work. The regulatory capital calculation continues to use only losses above the threshold set by OSFI.
- The ILM early warning was tightened so that a rise toward 1.0 is seen well before it moves capital.

## Review triggers

Operational Risk reopens the schedule when the annual scenario exercise shows a modelled loss above the amount in the operational risk limits schedule that requires a mitigation plan, when the loss component changes by more than 10% in a quarter, when the ILM crosses the early warning, or on an OSFI change to the operational risk chapter.

## Worked example

Current values. Suppose the regulatory operational risk capital requirement for the quarter is CAD 4,000.0 million.

1. Internal capital = 4,000.0 × (1 + 0.095) = CAD 4,380.0 million, a buffer of CAD 380.0 million.
2. The risk-weighted asset equivalent of the buffer is 12.5 × 380.0 = CAD 4,750.0 million. It is held in the internal capital assessment and is not part of regulatory RWA.
3. With an ILM of 0.97 the early warning (above 0.95) is active, so Operational Risk reports the movement and its drivers to the Operational Risk Committee.
4. A loss of CAD 8,100 is above the capture threshold and is recorded in Bulwark; a loss of CAD 6,900 is not.
