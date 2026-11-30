---
title: "Margin Requirement Calculation"
id: margin-requirement-calculation
division: wealth
classification: internal
doc_type: calculation-methodology
owner: "Head of Direct Investing"
version: "2.5"
effective: 2026-02-23
review: 2027-02-23
summary: "How the margin requirement, loan value, deficiency and margin call are calculated on margin accounts, with the regulatory minimum as the floor, house add-ons, concentration and options strategies."
systems: [quay, ballast]
products: [direct-investing, full-service-brokerage]
refers_to: [margin-requirement-calculation-parameters, direct-investing-pricing-and-parameters, sop-margin-calls-and-liquidation]
related: [direct-investing-operating-guide, full-service-brokerage-pricing-and-parameters, wealth-direct-investing-procedure, ciro-rules-compliance-mapping]
---

# Margin Requirement Calculation

## Purpose and scope

This methodology explains how Juniper Bay calculates how much a client may borrow against securities in a margin account, and when the client must add funds or sell. It applies to margin accounts in Juniper Direct Investing (on Quay) and to margin accounts in the Full-Service Brokerage Account (on Ballast). Margin is not allowed in registered plans (RRSP, TFSA, FHSA). The margin desk, the risk team, client service and advisors rely on the result, and the end-of-day margin run applies it to every account.

## Formula

**Step 1. Requirement by position.**

```text
Margin required (long) = Market value × Margin rate
Margin rate = greater of (Regulatory minimum rate, House rate)
Loan value = Market value × (1 − Margin rate)
```

The regulatory minimum is set by the Canadian Investment Regulatory Organization (CIRO). For listed long equity positions it depends on the security: securities on CIRO's List of Securities Eligible for Reduced Margin need 30%; other securities priced at CAD 2.00 or more need 50%; those from 1.75 to 1.99 need 60%; from 1.50 to 1.74, 80%; and those below 1.50 are not marginable (100%). CIRO refreshes its list each quarter.

**Step 2. Concentration add-on.** When a single position exceeds the concentration trigger, an add-on is added to that security's margin rate, which reduces its loan value.

**Step 3. Short positions.**

```text
Margin required (short stock priced at CAD 2.00 or more) = 150% of market value, credit included
```

**Step 4. Options strategies.**

```text
Long option: premium paid in full (no loan value)
Covered call: requirement of the underlying shares; the call adds no requirement
Short put (cash-secured not required): max( Underlying rate × Underlying value − Out-of-the-money amount,
                                            Minimum rate × Underlying value ) + Premium
```

Uncovered short calls are not permitted in retail margin accounts.

**Step 5. Equity and deficiency.**

```text
Account equity = Market value of longs − Market value of shorts − Debit balance + Credit balance
Deficiency = Total margin required − Account equity
```

A positive deficiency produces a margin call.

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| Market value | Closing price × quantity, by security | CAD | Ballast and Quay pricing |
| House rate | Juniper Bay's rate where above the regulatory minimum | % | Parameter schedule |
| Concentration trigger, add-on | Share of the account in one position, and the added rate | %, percentage points | Parameter schedule |
| Debit balance | Cash borrowed | CAD | Ballast |
| Out-of-the-money amount | Distance from strike to price on the position | CAD | Quay |

## Conventions

- The margin run is nightly after the close on prices and calculates every margin account. During the trading day, Quay applies the same logic to check each order against available loan value.
- Foreign securities convert to Canadian dollars at the day's rate before the calculation.
- Requirements use the higher of the regulatory minimum and the house rate; a security on the regulatory list may still be removed from the house list.
- Margin calls are issued by Wealth Operations in Ballast. The client has a short cure period set in the parameter schedule. If equity falls below the liquidation level, positions are sold without a further call.
- Interest is charged daily on the debit balance, as set in the account agreement, and is not part of the requirement.
- Amounts are rounded up to the cent for requirements and down for loan values.
- Accounts below the minimum equity for a margin account have their margin privileges restricted.

## Worked example

Illustrative values, not current parameters; the rates shown are the CIRO minimums only.

1. Day 1 closing positions: security A (on the reduced margin list) CAD 80,000; security B (price CAD 12) CAD 90,000; security C (price CAD 1.65) CAD 32,000. Debit balance CAD 105,000.
2. Requirement: 80,000 × 30% = 24,000; 90,000 × 50% = 45,000; 32,000 × 80% = 25,600. Total 94,600. Loan value = 202,000 − 94,600 = 107,400.
3. Equity = 202,000 − 105,000 = 97,000. Deficiency = 94,600 − 97,000 = −2,400 (an excess of 2,400), so no call.
4. Day 2: A falls 12% to 70,400; B falls 22% to 70,200; C falls 30% to 22,400 and its price drops to CAD 1.155, below CAD 1.50, so it needs 100%. Requirements: 21,120 + 35,100 + 22,400 = 78,620. Equity = 163,000 − 105,000 = 58,000. Deficiency = CAD 20,620, so a margin call is issued.
5. A short position of 1,000 shares priced at CAD 13 requires 150% of 13,000, or CAD 19,500.
6. A short put on 5 contracts (500 shares) with a strike of CAD 50, a share price of CAD 54 and a premium of CAD 2.10, using an assumed underlying rate of 20% and an assumed minimum of 10%: underlying value 27,000; out-of-the-money amount 2,000; first limb 5,400 − 2,000 = 3,400; second limb 2,700; the larger is 3,400, plus the premium of 1,050, equals CAD 4,450.

## Parameters

The calibrated parameters are the house margin rates above the CIRO minimum, the concentration trigger and add-on, the cure period for a margin call, the liquidation level, and the options rates. Current values are in the *Margin Requirement Calculation: Parameter Schedule*. Approval limits, the minimum equity for a margin account and the Full-Service Brokerage concentration review level are in the Direct Investing and Full-Service Brokerage pricing and parameter documents.

## Controls and governance

The Head of Direct Investing owns the method with Wealth Risk. The margin run is reconciled to the books each day. Margin calls, cures and liquidations are recorded with time stamps and reviewed weekly. Liquidations follow *Margin Calls and Liquidation* (SOP), and the list of reduced margin securities is updated within a day of each CIRO publication. The method is validated by Model Risk Management under the Model Risk Management Policy when rates or logic change.

## Regulatory basis

CIRO's investment dealer and partially consolidated rules set the minimum margin rates, the treatment of concentrated positions and the margin and risk reporting that dealers must follow. The rate list refers to CIRO's published Dealer Member margin requirements; the current text applies.

## Related documents

*Juniper Direct Investing: Staff Operating Guide*, *Full-Service Brokerage Account: Pricing and Risk Parameters*, *Juniper Direct Investing: Order Error and Trade Correction Procedure*, *CIRO Rules Compliance Mapping*, *Margin Calls and Liquidation* (SOP).
