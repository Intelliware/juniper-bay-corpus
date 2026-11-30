---
title: "Overdraft Protection: Pricing and Risk Parameters"
id: overdraft-protection-pricing-and-parameters
division: retail
classification: confidential:retail
doc_type: pricing-parameters
owner: "Head of Lending Products, Personal Banking"
version: "3.0"
effective: 2026-02-01
review: 2027-02-01
summary: "Confidential limit assignment, decision cut-off and suspension parameters for Overdraft Protection."
systems: [pilot, keelson, tidewater, bureau-gateway, salvage]
products: [overdraft-protection]
policies: [retail-credit-policy, model-risk-policy, new-product-approval]
related: [overdraft-protection-operating-guide, personal-loc-pricing-and-parameters, retail-credit-policy-limits-schedule, retail-personal-lending-overview, retail-pricing-committee-terms-of-reference]
---

# Overdraft Protection: Pricing and Risk Parameters

Overdraft Protection is an optional overdraft on personal chequing, with limits from CAD 100 to CAD 1,000 in steps of CAD 100. It costs CAD 5 in months it is used, plus daily interest. The non-sufficient-funds fee is CAD 10, the maximum allowed since March 2026 (charged at most once in two business days, and not when the shortfall is under CAD 10), and an item paid beyond the limit costs CAD 20. This document sets the confidential limit, decision and suspension rules. Staff guidance is in the *Overdraft Protection: Staff Operating Guide*. All figures are fictional and illustrative.

## How a decision is made

Pilot, the retail credit decision engine, decides each overdraft application using the bureau score from Bureau Gateway, the internal behaviour score and the client's deposit history from Tidewater. Under the *Retail Credit Decisioning Policy* the unsecured credit rules apply, including the thin-file referral rule. For overdraft specifically, Pilot applies an auto-decline cut-off of 575 on the bureau score. Branch staff cannot override the decline.

## Limit assignment

| Situation | Limit |
|---|---|
| New overdraft client with under 12 months of chequing history | Initial limit of CAD 300 |
| Established client | Steps of CAD 100 up to CAD 700 as the behaviour score allows |
| Limit above CAD 700 | Only where the client has held a deposit relationship for at least 3 years with no overdraft events in the last 12 months |
| Exception above the published maximum | Up to CAD 1,500, approved by the Head of Lending Products for a documented high-value relationship |

The limit is reviewed by Pilot each quarter. It may be reduced or removed with notice where the behaviour score drops or the account is misused.

## Suspension and hardship

An account that has been overdrawn for 45 consecutive days is frozen to new overdraft use. Keelson refers it to Salvage for a hardship-oriented contact; the first contact must be a support conversation under the *Financial Hardship Programme: Staff Operating Guide* and not a collections demand. Clients with a kept hardship arrangement are not moved forward on the overdraft.

## Fees

The published fees stand. Reversal of a non-sufficient-funds or overdraft fee follows the *Retail Pricing Exception Authorities*: a Branch Advisor may reverse one fee per client in 12 months and a Branch Manager up to three, after which the account is reviewed for hardship.

## Who may change what

| Parameter | Decision owner |
|---|---|
| Cut-off and decision rules | Chief Retail Credit Officer, through the Credit Risk Committee |
| Limit steps and the exception ceiling | Head of Lending Products |
| Fees | Retail Pricing Committee |

Pilot rule changes follow the *Model Risk Management Policy* validation steps before they go live.
