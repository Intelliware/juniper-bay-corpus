---
title: "Change Advisory Board: Minutes, 2026-05"
id: "cab-minutes-2026-05"
division: "technology"
classification: "confidential:technology"
doc_type: "minutes"
owner: "Head of IT Service Management"
version: "1.0"
effective: 2026-05-14
summary: "Minutes of the 14 May 2026 Change Advisory Board: independent review of tier 1 configuration changes after two incidents."
systems: [api-gateway, esb, devops]
related: [cab-terms-of-reference, change-mgmt-standard, technology-quarterly-review-fy2026-q2]
---

# Change Advisory Board: Minutes, 2026-05

## Attendees

Chair: Head of IT Service Management. Members present: change managers for Application Engineering, Infrastructure and Cloud and Operations Centres; representatives of Cyber Security and Technology Resilience; business change representatives for Personal Banking, Payments and Wealth. Secretary: Change Management Office.

## 1. Independent review for tier 1 configuration changes

Following the post-incident reviews of the Causeway and Slipway incidents, and the Technology and Cyber Risk Committee's request, the board considered how configuration-only changes reach production. Both incidents began as changes classed as standard and approved by a single peer.

**Decision:** tier 1 configuration changes require independent technical review by an engineer outside the owning team, submitted with a **lead time of 6 business days** except in an emergency. The change standard will be updated.

## 2. Change failure rate

The board reviewed the quarterly rate, which had risen. Contributing factors were the two incidents and late test environment refreshes. The Application Engineering change manager committed to refresh test data more often.

## 3. Pipeline-enforced controls

Shipwright can enforce separation of duties and attach test evidence automatically to change records. The board endorsed a rollout to the Application Engineering pipelines first.

## 4. Summer peak readiness

Operations Centres and the payments teams asked for a lighter change profile before the summer card and payments peak. The board agreed a reduced schedule for tier 1 payments systems in the weeks around the long weekends.

## Actions

| Action | Owner | Due |
|---|---|---|
| Update Technology Change Management Standard | Head of IT Service Management | 2026-06-30 |
| Pipeline evidence rollout plan | Head of Application Engineering | 2026-06-15 |
