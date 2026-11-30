---
title: "Underwriting Fee and Syndicate Economics"
id: underwriting-fee-allocation
division: capital-markets
classification: internal
doc_type: calculation-methodology
owner: "Head of Investment Banking (M&A, ECM, DCM)"
version: "1.3"
effective: 2026-03-09
review: 2027-03-09
summary: "How Juniper Bay splits an underwriting gross spread into its three components, allocates it among syndicate members and credits league tables."
systems: [deal-pipeline]
policies: [conflicts-of-interest]
refers_to: [underwriting-fee-allocation-parameters]
related: [ecm-operating-guide, dcm-operating-guide, conflicts-of-interest, capital-markets-investment-banking-m-a-ecm-dcm-overview, capital-markets-corporate-banking-overview]
---

# Underwriting Fee and Syndicate Economics

## Purpose and scope

When Juniper Bay Securities Inc. underwrites an equity or debt offering with other dealers, the issuer pays one gross spread that is divided among the syndicate. This methodology explains how the gross spread is set, how it splits into a management fee, an underwriting fee and a selling concession, how each member's share is worked out, and how revenue is shared inside the bank when Corporate Banking owns the issuer relationship. It applies to initial public offerings, follow-on and bought deals in equity capital markets, and investment-grade, high-yield and convertible offerings in debt capital markets. M&A advisory fees are negotiated separately and are outside this method. Target spreads and internal revenue shares are in the *Underwriting Fee and Syndicate Economics: Parameter Schedule*.

## Formula

Step 1. Gross spread in dollars:

```text
Gross spread = Offering value x Gross spread %
```

Step 2. The three components, using the split percentages for the deal type (they sum to 100%):

```text
Management fee     = Gross spread x Management %
Underwriting fee   = Gross spread x Underwriting %
Selling concession = Gross spread x Selling %
```

Step 3. A syndicate member's earnings:

```text
Management fee share     = Management fee x member's role share (agreed in the engagement letter)
Underwriting fee share   = Underwriting fee x member's commitment %
Selling concession share = Selling concession x (securities placed by the member / securities sold in total)
Member total             = sum of the three shares
```

Step 4. Internal sharing where Corporate Banking owns the relationship:

```text
Corporate Banking credit = Juniper Bay net underwriting revenue x Sharing %
Investment Banking keeps = Juniper Bay net underwriting revenue - Corporate Banking credit
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Offering value | Securities sold at the offer price | CAD | Bowline deal record |
| Gross spread % | Fee rate agreed with the issuer | percent of offering | Engagement letter |
| Management, Underwriting, Selling % | Split of the gross spread by component | percent | Parameter schedule |
| Role share | Division of the management fee among bookrunners | percent | Engagement letter |
| Commitment % | Share of the underwritten amount | percent | Underwriting agreement |
| Placed amount | Securities each member sold to investors | CAD | Final allocation book |
| Sharing % | Share of net revenue credited to Corporate Banking | percent | Parameter schedule |

## Conventions

- Gross spread is stated as a percentage of the offering value and is paid at closing. Over-allotment option fees follow the same split on the extra securities actually issued.
- For bought deals the underwriters commit before marketing, so the underwriting fee carries the full commitment risk; the split percentages still apply.
- Selling concession on securities placed with another dealer's clients is paid to the dealer that placed them. Unsold securities taken into inventory earn the underwriting fee only.
- League table credit for a bookrunned deal is the offering value divided equally among active bookrunners, unless the league table publisher specifies otherwise. Credit is recorded in Bowline at pricing, not at closing.
- Amounts are computed in Canadian dollars and rounded to the dollar at member level, with any rounding difference assigned to the lead bookrunner.
- Deals where Juniper Bay has a conflict are cleared under the *Conflicts of Interest Policy* before any revenue is booked.

## Worked example

Illustrative values, not current parameters. A CAD 400,000,000 follow-on equity offering carries an illustrative gross spread of 4.0% and an illustrative split of 22% management fee, 18% underwriting fee and 60% selling concession.

- Gross spread is CAD 16,000,000: management fee CAD 3,520,000, underwriting fee CAD 2,880,000 and selling concession CAD 9,600,000.
- Juniper Bay is lead bookrunner, with Co-lead A and Co-manager B as bookrunners and Co-manager C in the syndicate. Role shares of the management fee are 50%, 30%, 20% and 0%. Commitments are 40%, 25%, 20% and 15%. Shares of securities placed are 46%, 22%, 19% and 13%.

| Member | Management fee | Underwriting fee | Selling concession | Total |
|---|---|---|---|---|
| Juniper Bay | 1,760,000 | 1,152,000 | 4,416,000 | 7,328,000 |
| Co-lead A | 1,056,000 | 720,000 | 2,112,000 | 3,888,000 |
| Co-manager B | 704,000 | 576,000 | 1,824,000 | 3,104,000 |
| Co-manager C | 0 | 432,000 | 1,248,000 | 1,680,000 |

The four totals add to CAD 16,000,000. With three active bookrunners, each is credited CAD 133,333,333 of league table volume.

## Parameters

The calibrated parameters are the target gross spread for each deal type, the management, underwriting and selling split for equity and debt deals, and the share of net underwriting revenue credited to Corporate Banking. Current values are in the *Underwriting Fee and Syndicate Economics: Parameter Schedule*.

## Controls and governance

The Head of Investment Banking (M&A, ECM, DCM) owns the method. Bowline calculates the allocation, and Finance independently recomputes it before revenue is booked to Anchor. Allocation of the Corporate Banking credit is reviewed quarterly by the heads of Investment Banking and Corporate Banking. A spread below target needs approval from the Head of the relevant product, recorded in Bowline with the reason. Conflicts and wall-crossing controls are in the *Conflicts of Interest Policy*.

## Regulatory basis

Underwriting conduct and disclosure are governed by securities regulation and CIRO rules, including the requirement to disclose underwriting compensation in offering documents. Dealing with related issuers follows the *Conflicts of Interest Policy*. This document sets no regulatory limits.

## Related documents

*Equity Capital Markets: Staff Operating Guide*, *Debt Capital Markets: Staff Operating Guide*, *Conflicts of Interest Policy*.
