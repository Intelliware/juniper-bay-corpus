---
title: "Next-Best-Action Scoring"
id: next-best-action-scoring
division: digital
classification: internal
doc_type: calculation-methodology
owner: "Head of Personalization and Digital Marketing"
version: "1.6"
effective: 2026-06-15
review: 2027-06-15
summary: "How Wavelength ranks the offers and messages shown to a client by expected value, applies eligibility, suppression and contact caps, and measures the true effect of an action with control groups."
systems: [wavelength, estuary]
policies: [model-risk-policy, fair-treatment]
refers_to: [next-best-action-scoring-parameters, fair-treatment]
related: [next-best-action-scoring-parameters, wavelength-system-overview, digital-personalization-and-digital-marketing-overview, model-risk-policy, fair-treatment]
---

# Next-Best-Action Scoring

## Purpose and scope

This methodology explains how Juniper Bay decides which single offer, nudge or service message to show a client next in the Gull mobile app, in Shorefront online banking, in email and in push notifications. A next-best action is the highest-value message that the client is eligible for, is likely to respond to and is not blocked from receiving. Personalization and Digital Marketing owns the method, Wavelength applies it in real time, and the propensity models are built and hosted in Estuary. The method covers marketing and service messages for personal clients. It does not cover credit decisions, fraud alerts or regulatory notices, which are never ranked or suppressed by this process.

## Formula

```text
Step 1  Eligibility E(i) = 1 if client meets the product eligibility rules, the suitability
        check, has the required marketing consent for the channel, and is not suppressed;
        otherwise E(i) = 0
Step 2  Expected value of action i
        EV(i) = P(i) x V(i) x E(i)
        P(i) = Calibrated probability the client accepts action i within the response window
        V(i) = Expected value if accepted = 12-month expected margin - cost to serve
               - cost of the offer
Step 3  Qualify: keep action i only if P(i) >= Minimum propensity (by channel)
        and EV(i) >= Minimum expected value
Step 4  Rank qualified actions by EV(i), highest first
Step 5  Apply contact caps: walk down the ranking and send an action only if
        Contacts in the last 7 days < Weekly cap (by channel and overall)
        and the action has not been shown in its cooling-off period
Step 6  Measure uplift against the control group
        Uplift = Response rate (treated) - Response rate (control)
        Incremental value = Uplift x V x Number treated
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| P(i) | Propensity from the model for action i | 0 to 1 | Estuary model registry |
| V(i) | Value of action i if accepted | CAD | Finance-approved value tables in Wavelength |
| E(i) | Eligibility and suppression flag | 0 or 1 | Wavelength rules, client profile |
| Minimum propensity | Lowest propensity at which an action may be shown | 0 to 1 | Parameter schedule |
| Weekly cap | Maximum contacts per client in a rolling 7 days | Count | Parameter schedule |
| Control group | Randomly held-out clients who are not shown the action | Share of eligible clients | Parameter schedule |

## Conventions

- **Eligibility comes first.** A client who fails an eligibility rule, a suitability rule or a consent check has an expected value of zero, whatever the propensity. A credit offer is only eligible if the client's credit decisioning outcome allows it, and the marketing system never overrides a credit decision.
- **Suppression:** clients flagged as vulnerable under the *Fair Treatment of Customers and Vulnerable Clients Policy*, clients in a hardship arrangement, clients with an open complaint on the topic, and clients who opted out are suppressed from sales offers. They still receive service and safety messages.
- **Consent:** electronic messages follow the client's consent record under Canada's Anti-Spam Legislation and the Enterprise Privacy Policy.
- **Contact caps** are counted across channels and include messages sent by other Juniper Bay units that use Wavelength.
- **Cooling-off:** a declined or ignored offer is not repeated within its cooling-off period.
- **Value tables** are refreshed quarterly and use the same cost of funds and cost to serve as segment reporting.
- **Ties:** equal expected values are broken in favour of the action with the higher propensity, then the older creation date.
- **Rounding:** propensities to three decimal places and expected value to the cent.

## Worked example

Illustrative values, not current parameters. A client is eligible for four actions. The illustrative minimum propensity is 0.040, the illustrative minimum expected value is CAD 5.00 and the illustrative cap is 3 marketing contacts per rolling 7 days, of which 2 have already been sent.

| Action | P | V (CAD) | E | EV (CAD) | Result |
|---|---|---|---|---|---|
| Savings goal | 0.110 | 240 | 1 | 26.40 | Qualifies, rank 1 |
| Credit line increase | 0.052 | 610 | 0 | 0.00 | Not eligible (hardship flag), never shown |
| Travel card | 0.034 | 1,150 | 1 | 39.10 | Highest EV but P is below 0.040, so it does not qualify |
| Insurance quote | 0.080 | 135 | 1 | 10.80 | Qualifies, rank 2 |

Only one contact remains under the weekly cap, so the savings goal is shown and the insurance quote waits.

Uplift: in a test, 4.82% of treated clients take up the savings goal against 3.11% of the control group. Uplift = 1.71 percentage points. For 10,000 treated clients with V = CAD 240 the incremental value is 10,000 x 0.0171 x 240 = CAD 41,040, even though the propensity alone suggests 4.82% would have responded.

## Parameters

The calibrated parameters are the weekly contact caps by channel and overall, the minimum propensity for each channel, the minimum expected value, the control group size, the cooling-off periods and the suppression periods after a complaint or a declined offer. Current values are in the *Next-Best-Action Scoring: Parameter Schedule*.

## Controls and governance

The Head of Personalization and Digital Marketing owns the method. Propensity models are Tier 2 models validated by Model Risk Management under the Model Risk Management Policy, and the Model Risk Committee receives the validation results. Each quarter the team reviews the models for drift and for differences in outcomes across client groups, as the Fair Treatment policy requires, and Compliance reviews offer content. Every decision stores the model version, the rule outcomes and the ranking so that a client complaint can be investigated. Personalization and Digital Marketing reconciles the control-group counts to Wavelength's logs each month.

## Regulatory basis

Marketing messages follow Canada's Anti-Spam Legislation, PIPEDA and the Financial Consumer Protection Framework requirements on fair treatment and clear communication. The Responsible AI Policy governs the use of models in client-facing decisions, and OSFI's guidance on model risk applies to the propensity models.

## Related documents

*Wavelength System Overview*, *Estuary System Overview*, *Personalization and Digital Marketing: Unit Overview*, *Fair Treatment of Customers and Vulnerable Clients Policy*, *Model Risk Management Policy*.
