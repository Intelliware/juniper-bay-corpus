---
title: "Juniper Bay Asset Management: Unitholder NAV Review and Sign-off Procedure"
id: wealth-juniper-bay-asset-management-procedure
division: wealth
classification: internal
doc_type: procedure
owner: "Head of Juniper Bay Asset Management"
version: "1.4"
effective: 2026-04-20
review: 2027-04-20
summary: "How Fund Operations reviews and signs off the daily net asset value of the Juniper Bay funds."
systems: [fund-admin, galleon, custody-hub, ballast, quay]
products: [jb-mutual-funds, jb-etfs]
policies: [third-party-risk-policy, records-retention]
related: [wealth-juniper-bay-asset-management-overview, jb-mutual-funds-operating-guide, jb-etfs-operating-guide, wealth-wealth-operations-overview]
---

# Juniper Bay Asset Management: Unitholder NAV Review and Sign-off Procedure

## Purpose

This procedure sets out the daily review and sign-off of the net asset value (NAV) of each Juniper Bay Mutual Fund and Juniper Bay ETF. It ensures unitholders buy and sell at a correct price and that pricing errors are found and corrected quickly.

## Roles

| Role | Responsibility |
|---|---|
| NAV Analyst | Performs the daily review of the NAV package |
| Senior NAV Analyst | Second review and sign-off |
| Portfolio Manager | Confirms holdings, corporate actions and unusual prices |
| Investment Risk | Checks investment restrictions and liquidity |
| Head of Fund Operations | Approves late publication and error corrections |
| Navigator Fund Services | The fund administrator that calculates and publishes NAV |

## Daily steps

1. **Receive the package.** By the agreed time each business day, the administrator's NAV package for each fund arrives in Navigator Fund Services, with holdings, prices, accruals, expenses, flows and the proposed NAV per unit.
2. **Reconcile holdings.** The NAV Analyst reconciles positions to Galleon and Custody Hub. Breaks are cleared before sign-off.
3. **Price review.** The Analyst reviews price changes against tolerances and reviews any security without a new price, stale price or a manual price. Manual prices need a second approval and the pricing committee's rule on source.
4. **Corporate actions and flows.** Confirm that dividends, splits, mergers and the day's subscriptions and redemptions are reflected.
5. **Reasonableness.** Compare the NAV movement against the benchmark and the movement in similar funds. Investigate an unexplained difference.
6. **Second review and sign-off.** The Senior NAV Analyst reviews the exceptions and signs off in Navigator Fund Services. The NAV cannot be published without both signatures.
7. **Publish.** NAV is published to Ballast and Quay and to the data feeds for dealers. Direct Investing and advisors see the new value on their platforms.
8. **Record.** Exceptions, price overrides and approvals are logged.

## Pricing errors

- An error is any NAV that differs from the correct NAV by more than the materiality threshold set in the fund's policies.
- The NAV Analyst notifies the Head of Fund Operations and Investment Risk immediately.
- Where the error is material, affected unitholders are made whole and the fund is compensated, and the error is reported to the independent review committee and, where required, to the regulator.
- Root cause and corrective action are logged and reviewed monthly.

## Controls

- Two-person sign-off on every NAV.
- Month-end independent recalculation of a sample of funds.
- The administrator's service levels reviewed quarterly under the Third-Party Risk Management Policy.
- Records retained under the Records Management and Retention Policy.
