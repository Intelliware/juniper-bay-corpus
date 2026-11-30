---
title: "GIC Maturity, Renewal and Early Redemption"
id: sop-gic-maturity-and-redemption
division: retail
classification: internal
doc_type: sop
owner: "Head of Everyday Banking and Deposits"
version: "2.2"
effective: 2026-01-19
review: 2027-01-19
summary: "How maturity notices go out, how automatic renewal works, and how redeemable and non-redeemable GICs are redeemed early, including death and hardship cases."
systems: [tidewater, notify]
products: [gic, registered-plans]
policies: [fair-treatment, records-retention]
refers_to: [deposit-interest-accrual, deposit-interest-accrual-parameters]
related: [gic-operating-guide, gic-pricing-and-parameters, personal-fee-guide, sop-power-of-attorney-and-estates, registered-plans-operating-guide]
---

# GIC Maturity, Renewal and Early Redemption

## Purpose

Clients rely on their term deposits maturing and renewing as they were told. This procedure covers the maturity notice, the renewal rules, and the redemption of a Guaranteed Investment Certificate before maturity, so interest is calculated correctly and every exception is approved.

## Scope

Personal GICs held in Tidewater, registered and non-registered, redeemable, cashable and non-redeemable. Business term deposits and market-linked products are out of scope.

## Roles

| Role | Responsibility |
|---|---|
| Deposit Operations Analyst | Runs the maturity file, processes redemptions |
| Personal Banking Advisor | Takes the client's instruction in branch or by phone |
| Branch Manager | Approves non-redeemable early redemption on hardship |
| Head of Account Services Operations | Approves estate-related redemptions above the Manager's authority |

## Trigger and frequency

The maturity extract runs each business day. Notices are generated before maturity; early redemption starts on client request.

## Procedure

1. **Generate the notice list.** Each business day Tidewater selects GICs maturing in 35 days. The analyst checks the file counts against the prior day.
2. **Send the notice.** Signal Flag sends the maturity notice by the client's chosen channel, with the maturity date, the renewal rate for the same term as published that day, and how to change instructions. Returned mail is flagged in Lighthouse.
3. **Take the client's instruction.** The advisor records a request to renew, change term, or redeem in Tidewater up to the close of business on the day before maturity.
4. **Apply default renewal.** Where the client held the GIC under an automatic renewal instruction, Tidewater renews it at maturity at the rate for the same term; a non-redeemable GIC with no instruction is paid to the linked account with no renewal.
5. **Check the calculation.** The analyst reviews a daily sample of matured GICs and recomputes interest using the *Deposit Interest Accrual* method, tested against Tidewater's posted amount.
6. **Redeem a redeemable or cashable GIC early.** The advisor opens the redemption screen; Tidewater computes proceeds using the reduced-rate schedule for the time held, as set in the *Guaranteed Investment Certificates: Pricing and Risk Parameters*. The advisor reads the proceeds to the client before confirming.
7. **Non-redeemable GIC.** It cannot be redeemed except for the client's death, or documented hardship (serious illness, job loss, disability). The advisor collects the evidence and the Branch Manager approves.
8. **Estate cases.** For a deceased holder, the advisor follows *Power of Attorney and Deceased Client Accounts*, and the Head of Account Services Operations approves the redemption once the estate documents are verified.
9. **Registered GICs.** Before redeeming, the advisor confirms with the client that registered tax consequences will be reported on the plan; withholding is applied by Tidewater.
10. **Confirm.** Tidewater pays proceeds to the client's account and Signal Flag sends a confirmation.

## Controls

- Renewal rates are loaded from the approved rate sheet only; manual overrides are blocked.
- Maker-checker on hardship and estate redemptions.
- Daily reconciliation of matured principal to Anchor.
- Monthly review of renewals processed without a notice delivered.

## Exceptions and escalation

If a notice could not be sent (no address or invalid email), the GIC renews only if the client has a current automatic instruction; otherwise it is paid out and the Team Lead is informed. Complaints about renewal go to Compliance and are handled under *Complaint Handling*.

## Records

Notices, instructions, hardship evidence and redemption approvals are kept under the *Records Management and Retention Policy*.

## Service levels and measures

- Notices sent at least 30 days before maturity for every eligible GIC.
- Redemption requests completed the same business day.
- Interest recalculation discrepancies: any above CAD 1 escalated to the Team Lead.

## Related documents

*Guaranteed Investment Certificates: Staff Operating Guide*, *Guaranteed Investment Certificates: Pricing and Risk Parameters*, *Deposit Interest Accrual*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.1 | 2025-06-02 | Added hardship evidence list | Head of Everyday Banking and Deposits |
| 2.2 | 2026-01-19 | Added renewals-without-notice review | Head of Everyday Banking and Deposits |
