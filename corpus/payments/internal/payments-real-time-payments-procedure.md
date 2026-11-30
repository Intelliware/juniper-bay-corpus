---
title: "Real-Time Rail Mistaken Payment Return Request Procedure"
id: payments-real-time-payments-procedure
division: payments
classification: internal
doc_type: procedure
owner: "Head of Real-Time Payments"
version: "1.3"
effective: 2026-06-15
review: 2027-06-15
summary: "How Real-Time Operations handles a client's report of a mistaken or fraudulent real-time payment and asks the receiving institution for a return."
systems: [current, rtr-gateway, beacon, portside, gull]
products: [rtr-payments]
related: [payments-real-time-payments-overview, rtr-payments-operating-guide, fraud-awareness, payments-fraud-operations-procedure]
---

# Real-Time Rail Mistaken Payment Return Request Procedure

## Purpose

Real-Time Rail payments are final. The sender cannot cancel one once it is confirmed, and Juniper Bay Payments cannot take funds back from the receiver's account on its own. This procedure covers how Real-Time Operations helps a client who has sent a payment in error, or who has been tricked into sending one, by asking the receiving institution to return the funds. A return is not guaranteed.

## Roles

- **Client Service analyst:** takes the report and verifies identity.
- **Real-Time Operations analyst:** sends the return request.
- **Fraud Operations analyst:** takes over if fraud or a scam is suspected.
- **Real-Time Operations team lead:** reviews requests before they are sent.

## Steps

1. **Take the report immediately.** Ask the client for the payment reference, time, amount and receiver details. Verify identity with the client's usual call-back process, not by email.
2. **Triage the reason.** Mistaken amount or receiver, duplicate, unauthorized use of credentials, or a scam in which the client was deceived. Treat unauthorized use or scams as fraud and notify Fraud Operations immediately.
3. **Locate the payment** in Current and confirm that it has settled.
4. **Send the return request.** Create a request to the receiving institution through RTR Gateway with the reason and reference. Speed matters, since funds may be spent within minutes.
5. **Second check.** The team lead confirms the details and releases the request. The person who creates the request does not release it.
6. **Fraud actions.** For fraud, Fraud Operations also asks the receiving institution to freeze the account, records the case in Beacon and, if criteria are met, files a report under the AML/ATF programme with Compliance.
7. **Update the client.** Tell the client what has been requested, that the receiving institution decides, and when they will next hear from us. Give the client written confirmation through Portside or Gull.
8. **Follow up.** Chase the receiving institution each business day for five business days.
9. **Close.** Record the outcome. If funds return, credit the client. If not, advise the client of other options, including reporting to the police.

## Controls and records

- Every request records time of report, time of request and outcome, so the unit can report speed of response.
- Cases involving scams are reviewed by Fraud Operations for pattern analysis.
- Records are retained under the group retention schedule.
- A summary of requests and outcomes goes to the Head of Real-Time Payments each month.
