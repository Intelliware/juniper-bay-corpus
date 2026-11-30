---
title: "Digital Campaign and Personalized Offer Approval"
id: sop-campaign-approval
division: digital
classification: internal
doc_type: sop
owner: "Head of Personalization and Digital Marketing"
version: "2.2"
effective: 2026-06-15
review: 2027-06-15
summary: "How a digital campaign or personalized offer is specified, reviewed for compliance, consent and anti-spam, given frequency caps and a measurement plan, and approved for launch in Wavelength and Signal Flag."
systems: [wavelength, notify]
products: [mobile-app, online-banking]
policies: [privacy-policy, fair-treatment, digital-channel-standard, ai-use-policy, new-product-approval]
refers_to: [next-best-action-scoring, next-best-action-scoring-parameters]
related: [digital-personalization-and-digital-marketing-procedure, wavelength-system-overview, notify-runbook, privacy-policy, digital-adoption-metrics]
---

# Digital Campaign and Personalized Offer Approval

## Purpose

This procedure makes sure that every campaign, banner, in-app offer or notification sent to clients is lawful, respects the client's consent, is fair, and can be measured. It sets out who prepares, who checks and who approves, and what must exist before anything is switched on.

## Scope

Marketing and service messages to personal clients through the mobile app, Shorefront and the contact centre desktop, delivered by rules and by next-best-action offers in Wavelength, and push, SMS and email messages sent through Signal Flag. It does not cover regulated disclosures and transactional alerts, which are managed under their own owners.

## Roles

| Role | Responsibility |
|---|---|
| Campaign Manager | Writes the brief, configures rules and creatives |
| Personalization Analyst | Builds audiences and offer rules in Wavelength, runs the checks on eligibility |
| Marketing Compliance Reviewer | Reviews wording, disclosures and fairness |
| Privacy Office Analyst | Confirms the purpose, consent and data use |
| Product Owner | Confirms the offer terms and capacity to fulfil |
| Analytics Lead | Approves the measurement plan and the control group |
| Head of Personalization and Digital Marketing | Gives final approval and may stop a live campaign |
| Model Risk Management | Consulted where a new model or score drives the offer |

## Trigger and frequency

A campaign request is raised at least ten business days before the planned launch. Always-on offers are reviewed every six months and on any change to rules, terms or models.

## Before you start

You need a campaign request in the Wavelength workspace, the creative drafts, the audience definition with the data fields used, and the offer terms from the Product Owner. Offers based on the next-best-action score are configured using the model described in *Next-Best-Action Scoring*; its calibrated parameters are in the *Next-Best-Action Scoring: Parameter Schedule*, which Campaign Managers do not change.

## Procedure

1. **Submit the brief.** The Campaign Manager records the objective, the audience, the channel, the offer, the dates and the success measure in the request.
2. **Define the audience.** The Personalization Analyst builds the audience in Wavelength from approved data sources only, and records each field used. Sensitive fields such as health information, or inferences about vulnerability, are not allowed in targeting.
3. **Check eligibility and fairness.** The analyst checks that the offer is not shown to clients for whom it would be unsuitable, for example a credit offer to a client in a hardship arrangement or on a collections treatment, and that no group is excluded without a reason.
4. **Check consent and anti-spam rules.** The Privacy Office Analyst confirms that the channel consent exists for every recipient: express or implied consent for commercial electronic messages under Canada's anti-spam law, and the client's marketing preference in Lighthouse. Every message must identify the Bank, and email and SMS must carry a working unsubscribe that is honoured within ten business days or sooner.
5. **Review content.** The Marketing Compliance Reviewer checks the wording against the *Digital Channel Security and Accessibility Standard* and the *Fair Treatment of Customers and Vulnerable Clients Policy*: clear rates and fees, no misleading urgency, plain language, accessible formats and French versions.
6. **Set frequency caps.** The Personalization Analyst sets caps per client per channel and across channels, and sets a priority between campaigns so that service messages outrank marketing. The caps must be within the limits agreed by the Head of Personalization and Digital Marketing and documented in the campaign rules guide.
7. **Plan measurement.** The Analytics Lead approves the plan: a holdout control group, the primary measure, the guardrail measures such as complaints and opt-outs, and the date of the first read-out.
8. **Test.** The analyst sends test messages to staff devices, checks that targeting counts match the expectation, and checks that unsubscribe and preference changes take effect.
9. **Approve.** The Head of Personalization and Digital Marketing approves when all reviewers have signed in Wavelength. If the campaign uses a new model or a material change to a model, Model Risk Management confirms in writing that it can be used.
10. **Launch and monitor.** The Campaign Manager launches. For the first 48 hours, the analyst monitors send volume, opt-outs, complaints and error rates, and pauses the campaign if a guardrail is breached.
11. **Read out and retire.** At the planned date, the Analytics Lead publishes the results. Campaigns that do not meet their measure are ended or reworked.

## Controls

- Four-eyes review: nobody approves a campaign they configured.
- All approvals, versions of creative and the audience definition are stored with the campaign.
- Audits of a sample of live campaigns each quarter by Marketing Compliance.
- Suppression lists for do-not-contact, complaints and deceased clients are applied automatically.

## Exceptions and escalation

An urgent service message, such as a security warning, may be sent with approval from the Head of Personalization and Digital Marketing and Compliance without the full lead time, with the record completed afterward. A complaint that a message was unwanted goes to the Privacy Office and the campaign is paused if more than a few arise. Any suspected breach of consent is reported to the Privacy Office the same day.

## Records

Briefs, approvals, creatives, audience definitions and results are kept under the *Records Management and Retention Policy*.

## Service levels and measures

- Reviews completed within five business days of a complete submission.
- Unsubscribe requests processed within the legal limit.
- Opt-out and complaint rates per campaign.
- Share of campaigns with a holdout group and a read-out.

## Related documents

*Next-Best-Action Scoring*; *Next-Best-Action Scoring: Parameter Schedule*; *Enterprise Privacy Policy*; *Signal Flag Operations Runbook*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.0 | 2025-02-17 | First issue | Head of Personalization and Digital Marketing |
| 2.0 | 2025-12-01 | Fairness check and model approval added | Head of Personalization and Digital Marketing |
| 2.2 | 2026-06-15 | Holdout group made mandatory | Head of Personalization and Digital Marketing |
