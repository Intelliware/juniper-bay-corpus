---
layout: default
title: Classification
nav_order: 9
permalink: /classification/
---

# Classification

Every document has one classification, set in its front matter and reflected in its folder:

| Classification | Folder | Who may see it |
|---|---|---|
| <span class="cls-badge cls-public">public</span> | `corpus/<division>/public/` | Anyone. Product pages, fee guides, disclosures. |
| <span class="cls-badge cls-internal">internal</span> | `corpus/<division>/internal/` | Any employee. Policies, procedures, runbooks, system overviews. |
| <span class="cls-badge cls-confidential">confidential:&lt;domain&gt;</span> | `corpus/<division>/confidential/` | Only people with the domain's role. Strategy, budgets, limits, pricing parameters, recovery plans, minutes. |

The domain is the division's key, for example `confidential:payments` or `confidential:capital-markets`. Every document in a division's `confidential/` folder has that division's domain, so a loader can classify by folder.

## The classification rule

**A public or internal document never states a confidential fact.** It may refer to one: "approval limits are set out in the confidential limits schedule". That's what makes the corpus useful for access-control demos: someone without the role gets the referral, someone with it gets the figure.

Every confidential figure is recorded in `facts/<batch>.yaml` with the exact phrases (`terms`) that would give it away. `checks/check.py` fails if any of those phrases appears in a public or internal document. A term found in another domain's confidential document is reported as a warning: at this volume it's usually a coincidental figure, so a person checks it.

{: .note }
This site publishes every document, confidential ones included, so the whole bank can be read. The labels say how an access-controlled system should treat each one.

## Document types

| Type | Typical classification |
|---|---|
| Division overview, product sheet, public disclosure | public |
| Operating model, unit overview, procedure, staff operating guide, system overview, runbook, policy, terms of reference, compliance mapping, programme charter, calculation methodology, standard operating procedure | internal |
| Strategy, business plan, quarterly review, pricing and risk parameters, recovery plan, limits schedule, minutes, incident review, programme status report, third-party assessment, internal audit report, parameter schedule, security and investigation playbooks | confidential |
