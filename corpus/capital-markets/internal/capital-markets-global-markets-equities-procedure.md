---
title: "Pre-Trade Order Controls and Algorithm Change Procedure"
id: capital-markets-global-markets-equities-procedure
division: capital-markets
classification: internal
doc_type: procedure
owner: "Head of Global Markets – Equities"
version: "1.0"
effective: 2026-05-04
review: 2027-05-04
summary: "How pre-trade controls in Spinnaker are changed and tested, and how new or changed execution algorithms are approved."
systems: [equities-oms, meridian-risk, market-data-hub]
products: [equity-trading]
policies: [change-mgmt-standard, sdlc-standard, trading-limits-policy]
related: [capital-markets-global-markets-equities-overview, equity-trading-operating-guide, equities-oms-recovery-plan, trading-limits-policy]
---

# Pre-Trade Order Controls and Algorithm Change Procedure

## Purpose and scope

Pre-trade controls prevent erroneous or non-compliant orders from reaching the market. This procedure governs any change to those controls in Spinnaker, and any change to an execution algorithm or smart-order-routing logic. The control values themselves are in the confidential pricing and risk parameters document for Institutional Equities.

## Roles

- **Head of Global Markets – Equities:** approves business changes to control values.
- **Electronic trading lead:** raises and tests changes.
- **Application Engineering (Spinnaker):** builds and deploys changes.
- **Market Risk:** reviews changes that affect limits and risk exposure.
- **Compliance:** reviews changes that affect market-integrity controls.
- **Change Advisory Board (CAB):** approves the release.

## Procedure

1. **Request.** The electronic trading lead raises a change request with the purpose, current and proposed values, and risk assessment.
2. **Review.** Market Risk and Compliance review and record concurrence. A change that reduces a control (raising a collar, or a size limit) needs the Head of Global Markets – Equities.
3. **Test.** Engineering tests in the Spinnaker test environment, including negative tests that confirm the control blocks as intended, and replays of historical orders for algorithm changes.
4. **Approve.** The CAB approves the release under the *Technology Change Management Standard*. Changes outside market hours are preferred.
5. **Deploy.** Deployment is staged: a limited set of desks first, then all. Engineers monitor rejections and fill quality.
6. **Verify.** The next trading day, the electronic trading lead confirms controls are working through a production test order, recorded in the change record.
7. **Review.** Quarterly, Compliance reviews algorithm behaviour against best-execution and market-integrity obligations.

## Records

Change requests, test evidence, approvals and verification are retained in the change record. Algorithm source and parameter history is maintained under the *Secure Software Development Standard*.
