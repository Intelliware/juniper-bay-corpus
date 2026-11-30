---
title: "Cloud and Infrastructure Cost Chargeback: Parameter Schedule"
id: cloud-cost-chargeback-parameters
division: technology
classification: confidential:technology
doc_type: parameter-schedule
owner: "Head of Infrastructure and Cloud"
version: "1.5"
effective: 2026-11-01
review: 2027-11-01
summary: "The FY2027 unit rates, shared overhead rate, untagged surcharge and commitment utilization target used to charge cloud and infrastructure cost."
systems: [cloud-platform, private-cloud, anchor]
refers_to: [cloud-cost-chargeback]
related: [technology-strategy-fy2027, technology-business-plan-fy2027, cloud-migration-wave-3-charter, cloud-platform-system-overview]
---

# Cloud and Infrastructure Cost Chargeback: Parameter Schedule

## Purpose

This schedule holds the FY2027 rate card and charging parameters for the *Cloud and Infrastructure Cost Chargeback* methodology. The Chief Financial Officer approves it with the Chief Operating and Technology Officer each October, ahead of the fiscal year, and the rates are fixed from 1 November 2026 to 31 October 2027. The rates are confidential because they reveal the bank's platform cost position.

## Current parameters

| Parameter | Current value | Effective | Previous value | Approved by | Rationale |
|---|---|---|---|---|---|
| Compute rate | CAD 38.40 per vCPU-month | 2026-11-01 | CAD 36.90 | Chief Financial Officer | Higher licence and hardware refresh cost on Drydock |
| Memory rate | CAD 4.70 per GB-month | 2026-11-01 | CAD 4.55 | Chief Financial Officer | Memory price increases |
| Block storage rate | CAD 0.186 per GB-month | 2026-11-01 | CAD 0.192 | Chief Financial Officer | Savings from storage consolidation |
| Object storage rate | CAD 0.047 per GB-month | 2026-11-01 | CAD 0.051 | Chief Financial Officer | Greater use of lower-cost tiers |
| Network egress rate | CAD 61.00 per TB | 2026-11-01 | CAD 57.50 | Chief Financial Officer | Provider data transfer charges |
| Shared platform overhead rate | 6.5 percent of the direct charge | 2026-11-01 | 7.2 percent | Chief Financial Officer | Platform tooling spread across more usage |
| Untagged surcharge | 8 percent on untagged resources | 2026-11-01 | 5 percent | Chief Financial Officer | Raised to improve tag compliance |
| Commitment utilization target | 92 percent | 2026-11-01 | 88 percent | Chief Operating and Technology Officer | Limits unused commitment cost |

## Review triggers

Infrastructure and Cloud proposes a mid-year change only when:

- a provider changes its pricing by more than a tenth for a resource type;
- recovery against cost falls outside 97 to 103 percent for two consecutive months;
- commitment utilization drops below the target for a full quarter;
- a major migration wave changes the mix of platform usage.

## Worked example with current values

An application's production workload uses 96 vCPU, 384 GB of memory, 8,000 GB of block storage, 2,000 GB of object storage and 15 TB of network egress. All resources are tagged.

1. Compute = 96 × 38.40 = CAD 3,686.40.
2. Memory = 384 × 4.70 = CAD 1,804.80.
3. Block storage = 8,000 × 0.186 = CAD 1,488.00.
4. Object storage = 2,000 × 0.047 = CAD 94.00.
5. Network egress = 15 × 61.00 = CAD 915.00.
6. Direct charge = CAD 7,988.20.
7. Overhead = 7,988.20 × 0.065 = CAD 519.23.
8. Monthly charge = CAD 8,507.43.

Had CAD 1,000 of the direct charge been untagged, the surcharge of 8 percent would add CAD 80.00 and the overhead would be calculated on the larger direct charge.
