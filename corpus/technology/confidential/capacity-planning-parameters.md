---
title: "Infrastructure Capacity Planning: Parameter Schedule"
id: capacity-planning-parameters
division: technology
classification: confidential:technology
doc_type: parameter-schedule
owner: "Head of Infrastructure and Cloud"
version: "2.3"
effective: 2026-05-15
review: 2027-05-15
summary: "Current headroom thresholds by platform, peak event uplifts and planning horizon used in Juniper Bay's capacity planning."
systems: [mainframe, private-cloud, cloud-platform]
refers_to: [capacity-planning]
related: [sop-capacity-review, mainframe-modernization-status-report, technology-strategy-fy2027, technology-quarterly-review-fy2026-q4]
supersedes: [capacity-planning-parameters-v1]
---

# Infrastructure Capacity Planning: Parameter Schedule

## Purpose

This schedule holds the calibrated values behind the *Infrastructure Capacity Planning* methodology. The Head of Infrastructure and Cloud proposes them each May and the Technology and Cyber Risk Committee approves them. Headroom below the amber threshold starts a funded plan; headroom below the red threshold is reported to the Committee.

## Current parameters

| Parameter | Current value | Effective | Previous value | Approved by | Rationale |
|---|---|---|---|---|---|
| Mainframe headroom | Amber below 18.5 percent; red below 11.5 percent | 2026-05-15 | Amber 20.0, red 12.0 percent | Technology and Cyber Risk Committee | Lower levels as modernization moves workloads off the mainframe |
| Private cloud headroom | Amber below 26.5 percent; red below 15.5 percent | 2026-05-15 | Amber 25.0, red 15.0 percent | Technology and Cyber Risk Committee | Longer procurement lead times |
| Public cloud headroom | Amber below 13.5 percent; red below 7.5 percent, against quotas and commitments | 2026-05-15 | Amber 15.0, red 8.0 percent | Technology and Cyber Risk Committee | Elastic platform needs less reserve |
| Payday uplift | Payday uplift of 1.12 on the baseline peak | 2026-05-15 | 1.10 | Head of Infrastructure and Cloud | Observed growth in same-day payments on payday |
| Tax season uplift | Tax season uplift of 1.18 on the baseline peak, February to April | 2026-05-15 | 1.15 | Head of Infrastructure and Cloud | Higher digital filing and registered plan activity |
| Year-end uplift | Year-end uplift of 1.15 on the baseline peak, in October and the first week of November | 2026-05-15 | 1.12 | Head of Infrastructure and Cloud | Fiscal year-end batch and reporting load |
| Planning horizon | 18 months | 2026-05-15 | 12 months | Technology and Cyber Risk Committee | Matches the lead time for large hardware orders |

Where events overlap, the larger uplift applies; uplifts are not multiplied together.

## Review triggers

Infrastructure and Cloud reopens the schedule when:

- the forecast error exceeds the planning tolerance for two consecutive quarters;
- a platform moves tier or a workload migration changes its demand pattern;
- the mainframe modernization programme changes its schedule;
- a peak event exceeds its uplift by more than a quarter.

## Worked example with current values

A mainframe has usable capacity of 10,000 MIPS and a baseline peak of 6,900 MIPS, with planned growth of 5.5 percent a year. The tax season uplift applies.

1. Baseline peak after one year = 6,900 × 1.055 = 7,279.5 MIPS.
2. Forecast peak = 7,279.5 × 1.18 = 8,589.8 MIPS, or 8,590 MIPS after rounding.
3. Headroom = (10,000 − 8,590) ÷ 10,000 = 14.1 percent.
4. That is below the amber threshold of 18.5 percent and above the red threshold of 11.5 percent, so a funded plan is required.
