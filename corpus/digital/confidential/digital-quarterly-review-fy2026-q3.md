---
title: "Digital Banking Quarterly Business Review – FY2026 Q3"
id: digital-quarterly-review-fy2026-q3
division: digital
classification: confidential:digital
doc_type: quarterly-review
owner: "Chief Digital Officer"
version: "1.0"
effective: 2026-08-21
summary: "Digital Banking results against plan, KPIs, risk and control issues and actions for fiscal Q3 2026 (May to July 2026)."
systems: [gull, webbank, api-gateway, wavelength]
related: [digital-quarterly-review-fy2026-q2, digital-quarterly-review-fy2026-q4, digital-incident-review-04, mobile-app-platform-rebuild-status-report, digital-council-minutes-2026-05]
---

# Digital Banking Quarterly Business Review – FY2026 Q3

## Summary

Fiscal Q3 2026 covers May to July 2026. It was the best quarter of the year for availability and account opening. Expense was under plan. The main event was the Causeway rate limit incident at the end of June, reviewed in *Causeway Rate Limit Misconfiguration During Payday Peak: Post-Incident Review*. The Mobile App Platform Rebuild entered build with an amber status.

## Results against plan

| Measure | Actual | Plan |
|---|---|---|
| Operating expense | CAD 181.5 million | CAD 183.0 million |
| Gull monthly active users (quarter end) | 7.67 million | 7.62 million |
| Digital accounts opened through Gangway | 171,400 | 168,000 |
| Gull availability | 99.977% | 99.950% |
| Gangway completion rate | 69.8% | 69.0% |

Expense was CAD 1.5 million under plan following the hiring delay agreed in Q2. A summer student and graduate cohort is counted in the totals.

## Highlights

- The June recovery test of Gangway and the July test of Causeway were completed; Causeway met its objective.
- The seasonal new-to-Canada campaign for the newcomer package lifted Gangway completions among clients with limited credit history.
- Digital Product Analytics replaced the legacy event pipeline with the governed Tributary datasets.
- Accessibility defects older than 120 days were cleared.

## Risk and control issues

| Issue | Rating | Status |
|---|---|---|
| Causeway rate limit policy changes not tested under peak load | High | Peak load test now a release gate |
| Rebuild schedule risk on the biometric sign-in module | Medium | Escalated to the steering committee |
| Passkey recovery journey incomplete | Medium | Design in review with Cyber Security |
| Cloud cost per active user above plan | Low | Optimization work scheduled for Q4 |

## Actions

| Action | Owner | Due |
|---|---|---|
| Add a peak load test to the gateway policy release gate | Head of Enterprise Architecture | 2026-09-11 |
| Re-baseline the rebuild plan for the biometric module | Chief Digital Officer | 2026-09-25 |
| Review the passkey recovery design with the Chief Information Security Officer | Head of Digital Onboarding and Identity | 2026-09-30 |
| Report cloud unit cost by feature | Head of Digital Product Analytics | 2026-10-16 |
