---
title: "Card Services: Lost, Stolen and Emergency Replacement Card Procedure"
id: retail-card-services-procedure
division: retail
classification: internal
doc_type: procedure
owner: "Head of Card Services"
version: "3.1"
effective: 2026-05-18
review: 2027-05-18
summary: "How Card Operations and the Contact Centre block a lost or stolen credit card, check for fraud, issue a replacement and arrange emergency access."
systems: [cardinal, switchyard, beacon, lighthouse, chorus, gull]
products: [cash-back-card, travel-rewards-card, low-rate-card, secured-card, credit-card]
policies: [pci-standard, fraud-mgmt-policy, kyc-standard]
related: [retail-card-services-overview, cardinal-runbook, retail-contact-centre-overview, payments-fraud-operations-overview, fraud-awareness]
---

# Card Services: Lost, Stolen and Emergency Replacement Card Procedure

## Purpose and scope

This procedure tells Card Operations and Contact Centre agents how to handle a report that a personal credit card is lost, stolen or compromised, and how to arrange a replacement and emergency access abroad. It applies to all personal credit cards. Debit cards are covered by the *Debit Card Operating Guide*.

## Roles

| Role | Responsibility |
|---|---|
| Contact Centre Agent | Takes the report, authenticates the client, blocks the card |
| Card Operations Analyst | Issues replacements, handles exceptions and expedited requests |
| Card Fraud Liaison | Works with Fraud Operations when unauthorised transactions are found |
| Card Operations Team Lead | Approves emergency replacement exceptions |

## Steps

1. **Authenticate the client.** Authenticate using the Chorus and Mooring flow. If the client cannot be authenticated, do not disclose any card details; offer the client a temporary block only, and ask them to authenticate in the mobile app or in branch.
2. **Block the card.** In Cardinal, set the card status to the correct reason code: lost, stolen or compromised. A block takes effect on authorizations through Switchyard immediately. Clients may also freeze a card in the mobile app.
3. **Review recent transactions.** Read the recent transactions with the client. Mark unrecognised items as disputed. If the pattern suggests fraud, hand the case to the Card Fraud Liaison, who coordinates with Beacon case queues.
4. **Choose the replacement.** Order a replacement card. Confirm the mailing address in Lighthouse and offer the mobile wallet option so the client can pay immediately once their digital card is provisioned.
5. **Explain timing and activation.** Tell the client the standard delivery window and how to activate the new card. The old number stops working and recurring payments may need updating.
6. **Emergency replacement.** For a client travelling, the agent raises an emergency replacement request. The Card Operations Analyst confirms identity, and the team lead approves delivery to a branch or an agreed address. Use a Travel Rewards Card benefit if applicable.
7. **Record.** Record the call in Lighthouse and note any disputes opened, the reason code and the delivery details.
8. **Follow-up.** Card Operations checks that the replacement was dispatched and that disputed items are opened in Cardinal.

## Controls

- Replacement cards are not sent to an address changed within the last few days without a second verification.
- Daily report of blocked cards without replacement orders.
- Quality sampling of calls by Contact Centre quality assurance.
- Card data is never recorded in free-text notes, in line with the *Payment Card Data Security Standard*.

## Records

Reason codes, calls, dispute references and delivery proofs are retained under the *Records Management and Retention Policy*.
