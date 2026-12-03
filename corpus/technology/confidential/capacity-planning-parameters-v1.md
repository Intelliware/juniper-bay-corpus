---
title: "Infrastructure Capacity Planning: Parameter Schedule (superseded)"
id: capacity-planning-parameters-v1
division: technology
classification: confidential:technology
doc_type: parameter-schedule
owner: "Head of Infrastructure and Cloud"
version: "2.2"
effective: 2025-11-14
review: 2026-05-15
summary: "Superseded version of the Infrastructure Capacity Planning: Parameter Schedule, in force from 2025-11-14 until 2026-05-15."
systems: [mainframe, private-cloud, cloud-platform]
refers_to: [capacity-planning-parameters, capacity-planning]
related: [capacity-planning-parameters, sop-capacity-review]
superseded_by: capacity-planning-parameters
---

# Infrastructure Capacity Planning: Parameter Schedule (superseded)

**Superseded.** This version applied from 2025-11-14 until 2026-05-15. It was replaced by the *Infrastructure Capacity Planning: Parameter Schedule*, which holds the values in force now. Use the current schedule for any calculation, quote or decision made from 2026-05-15. This version is kept for the record: it explains the values behind decisions made while it applied, for example when a file is reviewed or a past calculation is checked.

## Purpose

This schedule held the calibrated values behind the *Infrastructure Capacity Planning* methodology. The Head of Infrastructure and Cloud proposes them each May and the Technology and Cyber Risk Committee approves them. Headroom below the amber threshold starts a funded plan; headroom below the red threshold is reported to the Committee.

## Parameters

| Parameter | Value | Effective | Approved by |
|---|---|---|---|
| Mainframe headroom | Amber below 20.0 percent; red below 12.0 percent | 2025-11-14 | Technology and Cyber Risk Committee |
| Private cloud headroom | Amber below 25.0 percent; red below 15.0 percent | 2025-11-14 | Technology and Cyber Risk Committee |
| Public cloud headroom | Amber below 15.0 percent; red below 8.0 percent, against quotas and commitments | 2025-11-14 | Technology and Cyber Risk Committee |
| Payday uplift | Payday uplift of 1.10 on the baseline peak | 2025-11-14 | Head of Infrastructure and Cloud |
| Tax season uplift | Tax season uplift of 1.15 on the baseline peak, February to April | 2025-11-14 | Head of Infrastructure and Cloud |
| Year-end uplift | Year-end uplift of 1.12 on the baseline peak, in October and the first week of November | 2025-11-14 | Head of Infrastructure and Cloud |
| Planning horizon | 12 months | 2025-11-14 | Technology and Cyber Risk Committee |

Where events overlap, the larger uplift applies; uplifts are not multiplied together.

## Review triggers

Infrastructure and Cloud reopens the schedule when:

- the forecast error exceeds the planning tolerance for two consecutive quarters;
- a platform moves tier or a workload migration changes its demand pattern;
- the mainframe modernization programme changes its schedule;
- a peak event exceeds its uplift by more than a quarter.
