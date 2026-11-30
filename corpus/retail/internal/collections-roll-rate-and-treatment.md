---
title: "Collections Roll Rates and Treatment Strategy"
id: collections-roll-rate-and-treatment
division: retail
classification: internal
doc_type: calculation-methodology
owner: "Head of Collections and Recoveries"
version: "2.2"
effective: 2026-03-01
review: 2027-03-01
summary: "How Juniper Bay defines delinquency buckets, measures roll rates, segments accounts by behaviour score, assigns contact strategies, tests hardship eligibility and times charge-off and recovery."
systems: [salvage, keelson, cardinal]
policies: [retail-credit-policy]
refers_to: [collections-roll-rate-and-treatment-parameters]
related: [sop-collections-early-stage, sop-hardship-arrangements, sop-charge-off-and-agency-placement, hardship-programme-operating-guide, retail-collections-and-recoveries-procedure]
---

# Collections Roll Rates and Treatment Strategy

## Purpose and scope

This methodology describes how Salvage groups delinquent personal credit accounts into buckets, measures how many accounts and how much balance moves from one bucket to the next, assigns each account to a treatment strategy and decides when an account is charged off or placed with an external agency. It applies to credit cards, personal loans, personal lines of credit and overdrafts serviced in Cardinal and Keelson. Mortgages are managed in Mooring Servicing and are not covered. Collections strategy, credit risk, finance and the contact centre rely on it.

## Formula

```text
Step 1  Days past due             DPD = calendar days since the oldest unpaid minimum or instalment due date
Step 2  Cycle bucket              Bucket k = ceiling(DPD / 30) payment cycles past due; Current is bucket 0; the last bucket is the charge-off bucket
Step 3  Roll rate                 Roll(b → b+1) = balance (or accounts) in bucket b at month start that is in bucket b+1 at month end / balance in b at month start
Step 4  Flow to charge-off        Flow(b) = product of Roll rates from bucket b to the charge-off bucket
Step 5  Expected loss on a bucket Loss(b) = Balance(b) × Flow(b) × (1 − Recovery rate)
Step 6  Recovery rate             Recovery = recoveries received / balance charged off
Step 7  Net write-off rate        NWO = (charge-offs − recoveries) / average receivables, annualized
Step 8  Segment                   Segment = band of the behaviour score at the time the account first becomes past due
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| DPD | Days past due | days | Salvage, from Cardinal and Keelson |
| k | Cycle bucket: number of payment cycles past due | count | Salvage |
| Balance(b) | Balance of accounts in bucket b | CAD | Salvage |
| Roll(b → b+1) | Share of the bucket that moves to the next | decimal | Salvage monthly vintage report |
| Behaviour score | Internal score of repayment behaviour | points | Pilot |
| Recovery | Share of charged-off balance later recovered | decimal | Salvage |

## Conventions

- **Collections stages.** Salvage also maps each bucket to the named stages and treatments in the *Retail Collections Strategy*. This methodology works in cycle buckets because roll rates are measured month to month.
- **Counting.** A day is counted from the due date of the oldest unpaid amount. A payment that clears the past-due amount returns the account to Current. A partial payment does not change the bucket unless it clears the oldest unpaid amount.
- **Month-end snapshot.** Roll rates are measured at month end, using balances at the start of the month and bucket at the end. Balances and accounts are tracked separately, and both are reported.
- **Segments.** Behaviour score bands decide how quickly the account is contacted and by what channel. A score is fixed on the first day the account becomes past due so that the strategy does not change from day to day.
- **Contact rules.** All contact follows permitted hours and frequencies set in the *Retail Credit Policy*, and a client who is in a hardship arrangement being kept does not move forward in collections.
- **Hardship.** An account is eligible for hardship help when the client shows a change in circumstances that reduces ability to pay, and has not breached more than the permitted number of earlier arrangements. The relief may include a reduced interest rate, reduced payments or a term extension.
- **Charge-off.** An account is charged off when it reaches the charge-off day in the *Retail Collections Strategy* and the schedule, which is the last cycle bucket for cards. Accounts under a bankruptcy or consumer proposal, confirmed fraud and deceased accounts follow their own timing.
- **Placement.** An account moves to external collections at the placement day unless an exclusion applies, such as a kept hardship arrangement, an open complaint, an undecided dispute or a vulnerability flag, as in *Charge-Off and Collection Agency Placement*.
- **Recoveries.** Recoveries after charge-off are credited to the account in Salvage and reported net of agency fees.

## Worked example

Illustrative values, not current parameters. Receivables in Current are 100,000 thousand dollars at the start of a period. Observed monthly roll rates are: bucket 0 to bucket 1, 2.4%; bucket 1 to 2, 31%; 2 to 3, 52%; 3 to 4, 68%; 4 to 5, 78%; 5 to 6, 84%; and bucket 6 to charge-off, 90%.

1. Bucket balances follow the chain: 2,400.0 in bucket 1; 744.0 in bucket 2; 386.9 in bucket 3; 263.1 in bucket 4; 205.2 in bucket 5; 172.4 in bucket 6; and 155.1 reaching charge-off.
2. Flow to charge-off from bucket 1 = 0.31 × 0.52 × 0.68 × 0.78 × 0.84 × 0.90 = 6.46%. From bucket 2 it is 20.85%.
3. With a recovery rate of 18%, expected loss on the 2,400 in bucket 1 = 2,400 × 6.46% × (1 − 0.18) = 127.2 thousand dollars.

For the net write-off rate, a portfolio with charge-offs of 41.2 million dollars in a quarter, recoveries of 6.4 million and average receivables of 5,900 million has an annualized rate of (41.2 − 6.4) / 5,900 × 4 = 2.36%. Its recovery rate is 6.4 / 41.2 = 15.5%.

## Parameters

The calibrated parameters are named here and valued in the *Collections Roll Rates and Treatment Strategy: Parameter Schedule*:

- behaviour score thresholds for each segment;
- the first-contact day by segment;
- hardship rate reductions by product;
- charge-off days by product;
- agency placement days;
- planning recovery rates by product.

## Controls and governance

The Head of Collections and Recoveries owns the method; the Chief Retail Credit Officer approves changes to charge-off and placement days. Roll rates are published monthly to the Credit Risk Committee and compared with the amber and red triggers in the *Retail Credit Policy: Limits and Delegated Authorities Schedule*. Finance reconciles charge-offs and recoveries to the general ledger monthly. Collections quality assurance listens to 40 calls per agent group each month, and Retail Compliance reviews hardship decisions for consistency with the stated criteria. A defect that causes contact outside permitted hours is reported as a conduct incident.

## Regulatory basis

OSFI's guidance on credit risk and the accounting standard for impairment drive how and when balances are written off. The *Financial Consumer Protection Framework Regulations*, provincial collection agency and debt collection laws, and the *Criminal Code* limits on harassment govern how clients may be contacted. The Financial Consumer Agency of Canada expects fair treatment of clients in difficulty and has published guidance on relief options. PIPEDA governs sharing data with agencies.

## Related documents

*Early-Stage Collections Contact*, *Financial Hardship Arrangements*, *Charge-Off and Collection Agency Placement*, *Financial Hardship Programme: Staff Operating Guide*.
