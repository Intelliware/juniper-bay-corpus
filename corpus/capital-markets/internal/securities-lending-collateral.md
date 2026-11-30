---
title: "Securities Lending Fees and Collateral Haircuts"
id: securities-lending-collateral
division: capital-markets
classification: internal
doc_type: calculation-methodology
owner: "Head of Prime Services and Securities Lending"
version: "1.6"
effective: 2026-02-16
review: 2027-02-16
summary: "How Juniper Bay accrues securities lending fees and rebates, sizes collateral with haircuts and margin, and calls or returns collateral each day."
systems: [collateral-mgmt, custody-hub]
refers_to: [securities-lending-collateral-parameters, prime-brokerage-pricing-and-parameters]
related: [prime-brokerage-operating-guide, capital-markets-prime-services-and-securities-lending-overview, capital-markets-prime-services-and-securities-lending-procedure, prime-brokerage-product-sheet, collateral-optimization-charter]
---

# Securities Lending Fees and Collateral Haircuts

## Purpose and scope

When Prime Services lends securities, the borrower provides collateral worth more than the loan, pays a lending fee, or receives a rebate on cash collateral. This methodology explains how Margin Call and Custody Hub value loans and collateral each day, how the collateral requirement is derived from a margin percentage and a haircut, how fees and rebates accrue, and how the net revenue is divided. It applies to loans of equities and bonds to hedge funds, asset managers and dealers, including loans made as agent for custody clients. Haircuts, margin percentages and revenue splits are in the *Securities Lending Fees and Collateral Haircuts: Parameter Schedule*. Counterparty exposure limits are in the *Prime Services: Pricing and Risk Parameters*.

## Formula

Step 1. Loan value and the collateral requirement:

```text
Loan value          = Quantity x market price (in loan currency, marked at the close)
Required collateral = Loan value x Margin % / (1 - Haircut)       market value of non-cash collateral
Required cash       = Loan value x Margin %                       cash collateral has no haircut
```

Step 2. Daily margin movement:

```text
Shortfall = Required collateral - Collateral held
Call      = Shortfall rounded up to the transfer increment, if Shortfall >= Minimum transfer amount
Return    = Excess rounded down to the increment, if Excess >= Minimum transfer amount
```

Step 3. Fee on loans against non-cash collateral, and rebate on cash collateral:

```text
Fee    = Loan value x Fee rate x days / 365
Rebate = Cash collateral x (Benchmark rate - Rebate spread) x days / 365     paid to the borrower
Net reinvestment revenue = Cash collateral x Reinvestment yield x days / 365 - Rebate
```

Step 4. Division of revenue between the bank and a custody client who owns the loaned securities:

```text
Client share = Fee x Client split %        Bank share = Fee x (1 - Client split %)
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Quantity, price | Shares or face amount, and closing price | units, CAD | Custody Hub, Ticker |
| Margin % | Collateral requirement as a percentage of loan value | percent | Parameter schedule |
| Haircut | Reduction applied to the market value of non-cash collateral | percent | Parameter schedule |
| Fee rate | Annual lending fee agreed with the borrower | basis points | Loan trade record |
| Benchmark, rebate spread | Overnight benchmark and the negotiated spread below it | percent | Ticker, trade record |
| Minimum transfer amount | Smallest call or return worth making | CAD | Parameter schedule |
| Client split | Share of fee passed to a custody client | percent | Parameter schedule |

## Conventions

- Fees and rebates accrue daily on actual/365 for Canadian-dollar loans and on actual/360 for US-dollar loans.
- Loans are marked to market at the close each business day. A loan in one currency against collateral in another is revalued with the same day's foreign exchange rate and carries the higher margin percentage.
- Margin calls issued by the cut-off settle the same day; later calls settle the next business day. Disputed calls are settled for the undisputed amount.
- A stock whose borrow cost exceeds the hard-to-borrow threshold in the *Prime Services: Pricing and Risk Parameters* is priced on request instead of using the standard fee.
- Collateral that falls outside the eligible list is substituted the same day; the haircut for ineligible collateral is 100 percent.
- Recalls and returns follow the settlement cycle for the security, which is T+1 in Canada.

## Worked example

Illustrative values, not current parameters. A borrower takes 400,000 shares at CAD 48.20, a loan value of CAD 19,280,000. The collateral is provincial bonds with an illustrative haircut of 6% and an illustrative margin of 104%.

- Required collateral = 19,280,000 × 1.04 / (1 − 0.06) = CAD 21,331,063.83.
- The next day the price rises to CAD 51.30, so the loan is worth CAD 20,520,000 and the requirement is CAD 22,702,978.72. The shortfall of CAD 1,371,914.89 exceeds the minimum transfer amount, so a call is issued.
- Fee: at an illustrative 45 basis points, three days of fee on CAD 20,520,000 is 20,520,000 × 0.0045 × 3 / 365 = CAD 758.96.
- Cash alternative: with cash collateral at an illustrative 103% of the original loan, the cash is CAD 19,858,400. With a benchmark of 2.25% and a rebate spread of 0.30%, seven days of rebate is CAD 7,426.50. If the cash is reinvested at 2.37%, it earns CAD 9,026.05 and the net reinvestment revenue is CAD 1,599.55.

## Parameters

The calibrated parameters are the margin percentages, the haircut for each collateral type, the minimum transfer amount and increment, the call cut-off, the client split of fees and the bank's share of net reinvestment revenue. Current values are in the *Securities Lending Fees and Collateral Haircuts: Parameter Schedule*. Counterparty and borrower exposure limits are in the *Prime Services: Pricing and Risk Parameters*.

## Controls and governance

The Head of Prime Services and Securities Lending owns the method. Margin Call applies the haircut table by security identifier; changes to the table are made by two staff (maker and checker) and take effect only after Wholesale Credit Risk approves them. Middle Office reconciles loan and collateral positions between Margin Call and Custody Hub every day and investigates breaks above the tolerance in the operating guide. Collateral optimization decisions follow the *Collateral Optimization: Programme Charter*.

## Regulatory basis

Securities financing exposures are capitalized under OSFI's Capital Adequacy Requirements, and liquidity treatment of collateral follows OSFI's Liquidity Adequacy Requirements. CIRO rules govern the dealer's own financing activity. Master agreements follow market-standard securities lending documentation.

## Related documents

*Prime Services: Staff Operating Guide*, *Prime Services: Pricing and Risk Parameters*, *Collateral Optimization: Programme Charter*.
