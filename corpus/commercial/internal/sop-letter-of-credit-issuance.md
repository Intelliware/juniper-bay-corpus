---
title: "Letter of Credit Issuance and Document Examination"
id: sop-letter-of-credit-issuance
division: commercial
classification: internal
doc_type: sop
owner: "Head of Trade Finance"
version: "2.4"
effective: 2026-04-27
review: 2027-04-27
summary: "How Trade Finance reviews a letter of credit application, screens for sanctions and dual-use goods, issues the credit, examines documents and handles discrepancies and payment."
systems: [tradewind, breakwater]
policies: [aml-atf-policy, credit-risk-policy]
refers_to: [trade-finance-fees, trade-finance-fees-parameters]
related: [letters-of-credit-operating-guide, letters-of-credit-pricing-and-parameters, commercial-trade-finance-procedure, sema-compliance-mapping]
---

# Letter of Credit Issuance and Document Examination

## Purpose

A letter of credit is the bank's own undertaking to pay against compliant documents. It must therefore be issued only for approved clients, for lawful trade, with terms the bank can examine against. This procedure covers the application, screening, issuance and the examination of presented documents, up to payment or refusal.

## Scope

Import and standby letters of credit issued through Tradewind under the international rules for documentary credits and standbys. Export credits advised or confirmed by the bank follow the *Trade Finance: Unit Overview*.

## Roles

| Role | Responsibility |
|---|---|
| Trade Finance Relationship Manager | Takes the application and confirms the credit line |
| Trade Operations Officer | Reviews terms, issues, examines documents |
| Trade Checker | Independent second review of issuance and examination |
| Sanctions Analyst | Clears Breakwater alerts on parties, vessels and ports |
| Trade Compliance Officer | Reviews dual-use goods and high-risk jurisdiction cases |
| Head of Trade Finance | Approves exceptions and large refusals |

## Trigger and frequency

A signed application from a client with an approved facility or cash margin. Document examination starts when documents are presented, with the examination period starting the banking day after receipt.

## Before you start

A current line or cash margin in Fathom, the applicant's Know Your Client record, and the proforma invoice or contract.

## Procedure

1. **Receive the application.** The Relationship Manager checks the application is signed under the client's authority and enters it in Tradewind.
2. **Check credit.** The Manager confirms headroom on the facility, or a cash margin booked, for the amount plus tolerance. Unsecured limits and margin rules are in the *Letters of Credit and Guarantees: Pricing and Risk Parameters*.
3. **Review the terms.** The Operations Officer checks that terms are clear and examinable: documents required, latest shipment and expiry dates, the presentation period, incoterms and a clean description of goods. Unclear terms are corrected with the applicant.
4. **Screen.** The Officer runs every party, vessel, port and the goods description through Breakwater. The Sanctions Analyst clears each alert with a note. Goods that might be controlled or dual-use, or routes through high-risk jurisdictions, go to the Trade Compliance Officer, who decides to proceed, request a licence or decline.
5. **Calculate fees.** Tradewind applies the fee schedule using the method in *Trade Finance Fee and Exposure Calculation*, minimums included.
6. **Issue.** The Officer prepares the credit and the Checker verifies it against the application. Tradewind transmits it to the advising bank over the secure messaging network.
7. **Receive documents.** When documents are presented, the Officer logs the date and time in Tradewind and starts the examination clock.
8. **Examine.** Within five banking days following the day of presentation, the Officer examines the documents against the credit's terms and the international rules. The Checker reviews every examination before the result is released.
9. **If compliant,** the Officer authorises payment or acceptance according to the credit, and Tradewind debits the applicant's account or margin and settles with the presenting bank.
10. **If discrepant,** the Officer lists each discrepancy and notifies the applicant for a waiver decision, and tells the presenting bank in a single notice within the examination period. Refusal notices state each discrepancy and what is being done with the documents.
11. **Handle the waiver.** If the applicant waives, the Officer pays after the Relationship Manager confirms credit. If not, the documents are held at the presenter's disposal or returned.

## Controls

- Maker-checker on issuance, amendment and every examination result.
- Breakwater hits cannot be closed by the person who raised them.
- Tradewind refuses issuance beyond headroom without an approved exception.
- Monthly report of late examinations and aged discrepancy items.

## Exceptions and escalation

A missed examination deadline is escalated the same day to the Head of Trade Finance because the bank may lose the right to refuse. Any possible sanctions match that cannot be cleared goes to the Sanctions Analyst's manager and the *Enterprise AML/ATF and Sanctions Policy* process.

## Records

Applications, screening notes, issued credits, examinations and correspondence are retained in Tradewind and Archive Bay under the *Records Management and Retention Policy*.

## Service levels and measures

Issuance within one business day of a complete application; examination within the five-banking-day limit (target all); discrepancy rate by presentation; screening alerts closed same day.

## Related documents

*Letters of Credit and Guarantees: Staff Operating Guide*; *Trade Finance: Unit Overview*; *Meeting Special Economic Measures Act and Canadian sanctions regulations: Compliance Mapping*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.3 | 2025-04-28 | Added dual-use goods referral | Head of Trade Finance |
| 2.4 | 2026-04-27 | Clarified refusal notice content | Head of Trade Finance |
