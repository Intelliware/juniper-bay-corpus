---
title: "Payments Incident Review: Duplicate EFT Credit File"
id: payments-incident-review-02
division: payments
classification: "confidential:payments"
doc_type: incident-review
owner: "President, Juniper Bay Payments"
version: "1.0"
effective: 2026-04-02
summary: "Post-incident review of the March 2026 incident in which a business client's direct deposit file was processed twice through the ACSS Gateway."
systems: [acss-gateway, current, tidewater, portside]
related: [payments-risk-committee-minutes-2026-05, eft-pricing-and-parameters, eft-operating-guide, payments-quarterly-review-fy2026-q2]
---

# Payments Incident Review: Duplicate EFT Credit File

## Summary

On 12 March 2026 a business client's direct deposit file was submitted twice and processed twice, crediting 4,260 recipient accounts a second time with a total of CAD 3.18 million. The incident was rated Severity 2. Operations stopped further processing after the second credit batch was detected, and CAD 3.12 million was recovered by the next business day; the remaining CAD 0.06 million was recovered from the client within a week.

## Timeline (all times ET)

| Time | Event |
|---|---|
| 08:10 | Client submits file through Portside; Portside confirms receipt |
| 08:25 | Client resubmits after seeing a slow response; Portside records a new file reference |
| 08:40 | ACSS Gateway queues both files for the 11:00 same-day window |
| 11:05 | Both files are exchanged |
| 12:30 | A reconciliation alert on identical batch totals fires for the Payments Operations analyst |
| 13:10 | Incident commander declares Severity 2 |
| 13:50 | Recall requests sent to receiving institutions |
| next day | Recovery of CAD 3.12 million |

## Client impact

4,260 recipients, of whom 3,720 had already spent part of the funds. The client was informed within two hours. Juniper Bay Payments did not charge fees for the second file.

## Root cause

The duplicate check in the ACSS Gateway used the file reference. Portside generated a new reference on each submission, so the check did not trigger. No control compared file contents, batch totals or client identifiers across files in the same window. The reconciliation alert existed but was routed to a queue reviewed every two hours.

## What went well

- The reconciliation alert did detect the problem on the same day.
- Recall requests used the exchange procedure defined for the *Payments Canada by-laws and rules*.
- Client communication was fast and clear.

## What did not go well

- Detection took 1 hour 25 minutes after the files were exchanged.
- Some recipients were unable to return funds quickly.

## Actions

| Action | Owner | Due |
|---|---|---|
| Add duplicate detection on file hash, client and batch total in the ACSS Gateway | Head of EFT and Clearing | 2026-06-30 |
| Route identical-batch alerts to a real-time queue | Head of Payments Operations | 2026-04-30 |
| Show a clear confirmation message in Portside to prevent resubmission | Head of EFT Products, Payments | 2026-06-15 |
| Extend the duplicate check to cheque image files | Head of EFT and Clearing | 2026-06-30 |
