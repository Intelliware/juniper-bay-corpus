---
title: "Technology and Operations Strategy FY2027"
id: "technology-strategy-fy2027"
division: "technology"
classification: "confidential:technology"
doc_type: "strategy"
owner: "Chief Operating and Technology Officer"
version: "1.0"
effective: 2026-10-14
review: 2027-10-14
summary: "The FY2027 strategy for Technology and Operations: priorities, targets, investments and risks."
systems: [mainframe, cloud-platform, private-cloud, tributary, estuary, helm-iam, lookout]
policies: [cloud-standard, bcm-standard, operational-resilience-framework]
refers_to: [mainframe-modernization-charter, cloud-migration-wave-3-charter, zero-trust-security-charter, generative-ai-platform-charter]
related: [technology-business-plan-fy2027, technology-operating-model, technology-quarterly-review-fy2026-q4]
---

# Technology and Operations Strategy FY2027

## Purpose

This strategy sets the priorities, measurable targets and investment direction for Technology and Operations in FY2027 (November 2026 to October 2027). It was reviewed by the Technology and Cyber Risk Committee in September 2026 and is presented to the Executive Committee with the *Technology and Operations Business Plan and Budget FY2027*.

## Where we start

FY2026 closed with tier 1 availability inside plan, a cleaner audit position on access recertification, and the Wave 2 cloud migration delivered. Three weaknesses carry into FY2027: concentration of tier 1 workloads on the Bedrock mainframe, uneven recovery-test results across the resilience tier 1 estate, and a data lineage gap that keeps BCBS 239 mapping items open. The incident reviews of FY2026 (see the *Technology Incident Review* series) show that change and configuration, not hardware, remain the leading cause of client-visible disruption.

## Strategic priorities

1. **Run it safely.** Hold tier 1 availability at or above **99.964 percent** across the year, measured at the client channel rather than the component.
2. **Move off the mainframe, deliberately.** Deliver a **22 percent reduction in mainframe** processing consumption (MIPS) against the FY2026 exit baseline, by moving batch reporting, reference data and read-heavy inquiry traffic first. Tidewater and Keelson stay on Bedrock; see the *Mainframe Modernization: Programme Charter*.
3. **Land the cloud.** Have **68 percent of eligible workloads** running on Skyward by 31 October 2027, with the remainder carrying an approved exception from the Architecture Review Board. See the *Cloud Migration Wave 3: Programme Charter*.
4. **Trust nothing by default.** Complete phase 2 of Zero Trust Security: device posture checks on all workforce access paths and micro-segmentation of the payments zone.
5. **Make data and AI safe to scale.** Take the Generative AI Platform from pilot to a governed production service, with every use case tiered by the Data and AI Governance Council.
6. **Simplify.** Retire **45 applications** and close the architecture exceptions that have been open longer than two years.

## Investment direction

The business plan allocates the change budget roughly three-fifths to resilience, security and simplification, and two-fifths to growth enablement for the business divisions. Funding for Mainframe Modernization is protected; Wave 3 and Zero Trust phase 2 draw the largest increments.

## Principal risks

| Risk | Response |
|---|---|
| Delivery capacity: modernization and cloud waves compete for the same platform engineers | Sequence waves; hold Shipwright pipeline capacity as a shared constraint |
| Third-party concentration in one public cloud region | Region diversification rule set by the Technology and Cyber Risk Committee |
| Skills attrition in mainframe operations | Retention plan and knowledge capture with Operations Centres |
| Control drift during rapid change | Stricter Change Advisory Board gating for tier 1 changes |

## Governance

Progress is reported monthly to the Technology and Cyber Risk Committee and quarterly to the Risk Committee of the Board, using the same measures that appear in the quarterly business reviews.
