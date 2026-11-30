---
title: "Credit Limit Increase with Express Consent"
id: sop-card-limit-increase-consent
division: retail
classification: internal
doc_type: sop
owner: "Head of Card Services"
version: "1.8"
effective: 2026-03-02
review: 2027-03-02
summary: "How eligibility is assessed, offers are made and express consent is captured and evidenced for every credit card limit increase, and how decreases are handled."
systems: [cardinal, lighthouse, gull]
products: [credit-card, cash-back-card, travel-rewards-card, low-rate-card]
policies: [retail-credit-policy, fair-treatment, privacy-policy]
refers_to: [retail-application-scorecard, retail-application-scorecard-parameters]
related: [credit-card-operating-guide, credit-card-pricing-and-parameters, sop-card-application-decisioning, sop-card-statement-and-interest-review]
---

# Credit Limit Increase with Express Consent

## Purpose

Under the Bank Act a card limit may not be increased unless the cardholder has expressly asked for or agreed to that increase, each time. This procedure shows how Juniper Bay identifies eligible cardholders, makes offers and keeps proof that consent was given.

## Scope

It applies to personal credit cards in Cardinal, whether the increase is requested by the client or offered by the Bank, and to limit decreases. Commercial cards are outside scope.

## Roles

| Role | Responsibility |
|---|---|
| Card Portfolio Analyst | Runs the eligibility file and reviews the results |
| Contact Centre Agent or Branch Advisor | Takes client requests and captures verbal consent |
| Credit Underwriter | Decides requests outside automatic rules |
| Digital Product Owner, Gull | Owns the in-app consent journey |
| Card Services Compliance Liaison | Tests consent evidence each month |

## Trigger and frequency

An eligibility file is produced from the Pilot review every six months, according to the review cycle in *Credit card (all personal cards): Pricing and Risk Parameters*. A client request can come at any time.

## Before you start

Confirm identity under the usual authentication standard. For offers, check the Lighthouse record for do-not-contact and marketing consent flags and any vulnerability or hardship flag.

## Procedure

1. **Produce the eligibility file.** The Card Portfolio Analyst receives the list from Pilot and Cardinal of accounts passing the clean-payment and utilization tests described in *Retail Application Scorecard and Credit Limit Assignment*.
2. **Filter out the excluded.** Remove accounts with a hardship arrangement, a dispute under review, a fraud flag or a withdrawn marketing consent. The analyst records the count removed.
3. **Create the offer.** Cardinal stores each offer with the proposed new limit, an offer ID and an expiry date. The offer is shown in the Gull card screen or sent as a secure message.
4. **Capture consent in the app.** The client opens the offer in Gull, reads the new limit and chooses Accept. Gull records the client ID, timestamp, device, offer ID and exact wording shown.
5. **Capture consent by phone.** For a request by phone or in branch the agent reads the consent script, which states the current and new limits and that the client may decline. A verbal yes is recorded on the call recording and logged in Lighthouse with the offer ID.
6. **Apply the increase.** Cardinal applies the new limit only if a consent record exists for that offer ID. Without it, the update is rejected.
7. **Client-initiated requests.** The agent enters the request. Pilot decides within the automatic range; larger requests go to the Credit Underwriter, who may ask for income evidence. Consent is part of the request, but it is recorded again when the offer is accepted.
8. **Confirm in writing.** Within one business day a confirmation with the new limit and date goes to the client through Signal Flag or by mail.
9. **Decreases.** A decrease driven by risk is approved by the Credit Underwriter. The client is told in writing before it takes effect, except where a fraud or legal reason applies. A requested decrease from the client is processed the same day.
10. **Expiry.** An unaccepted offer lapses on its expiry date. It is never treated as consent and a fresh offer needs fresh consent.

## Controls

- System block in Cardinal: no limit increase without a consent record.
- Monthly sample by the Card Services Compliance Liaison of consents, checking the recording or app record against the account change.
- Gull consent text is controlled; any change goes through compliance approval and the design system.
- A daily exception report lists limit changes without matching consent. Any item is treated as an incident.

## Exceptions and escalation

A limit increased without consent is reversed at once and any interest or fees caused by it are refunded under *Interest and Fee Reversal Requests*. The Head of Card Services is notified the same day and decides whether regulatory reporting is needed with Compliance.

## Records

Offer IDs, consent records, call recordings and confirmations are kept under the *Records Management and Retention Policy*.

## Service levels and measures

Consent verified before the limit change in every case. Confirmations sent within one business day. Measures: acceptance rate, consent exceptions, sample failure rate.

## Related documents

*Credit Card Application Decisioning*; *Credit Card Statement Cycle and Interest Charge Review*; *Retail Credit Policy*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.7 | 2025-09-15 | Gull consent journey added | Head of Card Services |
| 1.8 | 2026-03-02 | Daily exception report added | Head of Card Services |
