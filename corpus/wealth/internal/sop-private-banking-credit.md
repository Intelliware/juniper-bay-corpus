---
title: "Private Banking Credit Requests"
id: sop-private-banking-credit
division: wealth
classification: internal
doc_type: sop
owner: "Head of Private Banking"
version: "1.9"
effective: 2026-07-20
review: 2027-07-20
summary: "How investment-secured and bespoke credit for Private Banking clients is structured, valued against portfolios, approved and monitored."
systems: [fathom, compass]
policies: [credit-risk-policy, retail-credit-policy]
refers_to: [commercial-debt-service-coverage, commercial-debt-service-coverage-parameters]
related: [private-banking-operating-guide, private-banking-pricing-and-parameters, wealth-private-banking-procedure, credit-risk-policy-limits-schedule]
---

# Private Banking Credit Requests

## Purpose

Private Banking clients borrow against investment portfolios, property and business interests. These loans are secured by assets whose value moves daily, so structure, lending values and monitoring matter as much as the client's income. This procedure covers a credit request from first conversation to monitoring.

## Scope

Securities-based lending, bespoke secured and unsecured credit, and real estate loans for Private Banking clients, adjudicated in Fathom. Standard residential mortgages follow the mortgage procedures and are out of scope.

## Roles

| Role | Responsibility |
|---|---|
| Private Banker | Client relationship, structure and recommendation |
| Portfolio Credit Analyst | Analysis, lending value calculation, memo |
| Private Banking Credit Officer | Independent adjudication within authority |
| Senior Credit Committee | Approves requests above delegated authority |
| Collateral Operations | Registers security, sets lending values and margin in Ballast |
| Head of Private Banking | Owns the procedure |

## Trigger and frequency

A client request for credit; daily collateral monitoring after funding; annual review of every facility.

## Before you start

Client Know Your Client record in Compass, a statement of net worth with evidence, the proposed collateral list and the borrowing purpose.

## Procedure

1. **Scope the request.** The Private Banker records in Fathom the purpose, amount, repayment source and proposed collateral, and confirms the client's suitability for borrowing under the *Suitability and Best Interest Standard*, including the risk of leveraged investing.
2. **Analyse the client.** The Analyst assesses cash flow, liquidity and net worth, and tests debt service where income supports repayment, using the method in *Commercial Cash Flow and Debt Service Coverage* adapted for personal income. Parameter levels for private clients are in the *Private Banking: Pricing and Risk Parameters*.
3. **Value the collateral.** For a portfolio loan, Collateral Operations calculates the lending value of each position using the loan-to-value rates in the *Private Banking: Pricing and Risk Parameters*, with reductions for concentration, illiquid or restricted holdings and securities in currencies other than the loan currency. The calculation is recorded in Ballast.
4. **Structure.** The Banker and Analyst agree the amount, rate, any maintenance and margin triggers, and prohibitions on pledging the same assets elsewhere. A pledge of securities held at another institution requires a control agreement.
5. **Draft the memo.** The Analyst completes the credit memo, covering client, purpose, repayment, collateral, concentration, structure and risks.
6. **Approve.** The Credit Officer adjudicates within delegated authority. Limits by role are in the *Credit Risk Policy: Limits and Delegated Authorities Schedule* and the pricing document; above them the request goes to the Senior Credit Committee. The Banker may not approve their own recommendation.
7. **Document and register.** Collateral Operations prepares the pledge agreement and registers security. Funds are released only after signed documents, acknowledgment of the margin terms and a clear sanction and conflicts check.
8. **Monitor daily.** Ballast revalues pledged assets each night and compares the loan to the lending value. If the loan exceeds the lending value, Collateral Operations issues a margin call and informs the Banker.
9. **Handle a call.** The Banker contacts the client the same day. The client may deposit funds, add collateral, repay or sell assets, in line with the deadline in the facility letter; failing that, Collateral Operations liquidates under the pledge agreement with the Credit Officer's approval.
10. **Review annually.** The Banker and Analyst review each facility yearly, revalue collateral, test concentration and confirm the client's financial position. Reviews overdue by more than a set period are reported to the Head of Private Banking.

## Controls

- Fathom blocks funding where required documents are missing.
- Lending values are loaded from one table owned by Credit Risk, and overrides need Credit Officer approval.
- Weekly reports on facilities in call, with ageing.
- Concentration alerts where a single issuer represents a large share of pledged assets.

## Exceptions and escalation

An exception to lending values or an unsecured bespoke request is approved one level above the standard approver and reported to the Senior Credit Committee quarterly. A client with repeated calls is considered for a reduced limit.

## Records

Applications, memos, valuations, agreements and monitoring reports are retained in Fathom, Ballast and Archive Bay under the *Records Management and Retention Policy*.

## Service levels and measures

Decision within five business days of a complete request; margin calls cured within the facility deadline; overdue reviews; share of facilities with documented concentration tests.

## Related documents

*Private Banking: Staff Operating Guide*; *Private Banking: Unit Overview*; *Credit Risk Policy: Limits and Delegated Authorities Schedule*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.8 | 2025-07-21 | Added control agreements | Head of Private Banking |
| 1.9 | 2026-07-20 | Concentration alerts | Head of Private Banking |
