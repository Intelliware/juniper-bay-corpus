# Writing guide for corpus documents

Read this before writing any document. It applies to people, subagents and `generator/generate.py` alike.

## Inputs

- **Your entries:** `catalogue/documents.yaml`, filtered by `batch`. Each entry fixes the document's `id`, `path`, `division`, `classification`, `doc_type`, `owner`, and usually its `title`, plus a `brief` saying what to cover. When `title` is null, choose a specific title yourself.
- **The world:** `_data/bank.yml` (divisions, units, entities, executive roles, public figures), `_data/systems.yml`, `_data/products.yml`, `_data/policies.yml`, `_data/committees.yml`, `_data/regulations.yml`. Use these names exactly.
- **Showcase facts:** `facts/showcase-packs.yaml`. Facts already published in openCG's showcase packs. Never contradict them. The showcase documents themselves are in the openCG repository under `demo/packs/`; read two or three for tone.

## File format

Write each document to its catalogue `path`. Front matter keys in this order:

```yaml
---
title: "Tidewater System Overview"         # the catalogue title when it has one
id: tidewater-system-overview              # catalogue id
division: technology                       # catalogue division
classification: internal                   # catalogue classification, exactly
doc_type: system-overview                  # catalogue doc_type
owner: "Head of Application Engineering"   # catalogue owner (a role)
version: "3.2"
effective: 2026-04-01                      # between 2024-01-01 and 2026-10-31; minutes use the meeting date
review: 2027-04-01                         # usually one year after effective; omit for minutes and reports
summary: "One sentence saying what the document is for."
systems: [tidewater, anchor]               # optional: ids from _data/systems.yml
products: [premium-chequing]               # optional: ids from _data/products.yml
policies: [bcm-standard]                   # optional: ids from _data/policies.yml
refers_to: [tidewater-recovery-plan]       # the catalogue's refers_to, plus any others you cite; catalogue ids only
related: [tidewater-runbook, anchor-system-overview]  # 2 to 5 catalogue ids, any division
---
```

Then the body:
- **First line `# <title>`**, identical to the front matter title.
- Sections with `##` headings. Tables and numbered steps where a real bank document would have them.
- **At least 250 words; aim for 400 to 900.** Product sheets 300 to 500. Minutes 400 to 700.
- No Liquid (`{{ }}` or `{% %}`) and no HTML.

## Voice

- Write as the bank's own staff would: plain, direct, specific. A procedure has steps, owners and controls. Minutes have attendees by role, decisions and actions.
- Canadian spelling: centre, cheque, colour, defence, licence (noun). Use names from `_data` as written.
- Fiscal year ends October 31. FY2026 is November 2025 to October 2026. Today is late in calendar 2026, so FY2026 results are known and FY2027 plans are being finalized.
- Cross-reference generously: name the systems, products, policies, committees and other documents involved, by their names in `_data` and their catalogue titles. That's what gives the knowledge graph something to find.

## What you must not write

- **No personal names.** People appear by role only ("the Head of Fraud Operations").
- **No real institutions, vendors, products or card networks:** no other banks, no software vendors, no cloud providers by name, no card networks. Say "the card networks", "the core banking vendor", "the public cloud provider". `checks/check.py` lists the banned names.
- **Real regulators and laws are fine by name** (OSFI, FINTRAC, PIPEDA, Guideline B-13). Describe their requirements in general terms only; never quote them or present the document as legal or regulatory guidance.
- **No client data,** even fictional named clients. Use anonymous examples ("a commercial client in the agriculture sector").

## The classification rule

**A public or internal document must never state a confidential fact. It may refer to one by the title of the confidential document that holds it:** "Approval limits are set in the *Credit Risk Policy: Limits and Delegated Authorities Schedule*."

For every **confidential** document you write:
1. Make its figures specific: thresholds, limits, budgets, targets, scores, recovery times, test results.
2. **Register each figure as a fact** in `facts/<your batch>.yaml`:

```yaml
facts:
  - id: tidewater-rto                      # unique; start with the document's subject
    statement: "Tidewater's recovery time objective is 90 minutes."
    classification: "confidential:technology"
    domain: technology
    terms: ["90 minutes"]                  # strings whose presence elsewhere would be a leak
    source: tidewater-recovery-plan        # the catalogue id of the document that states it
```

3. **Choose distinctive figures,** so their terms don't collide with ordinary text: CAD 37,500 rather than CAD 50,000; 87 minutes rather than 4 hours; 0.35 percentage points rather than 5%. Each term must be at least 5 characters. A term that collides with a figure a public or internal document needs is a bad term; pick a different figure.

For every **internal or public** document:
- State only public figures (from `_data` or public documents) and internal operational detail that isn't in a confidential document.
- Where a reader would want a confidential figure, point to the confidential document by title instead.

**Stay in your lane.** Don't state another division's confidential facts, even in a confidential document. Refer to that division's document by title.

## Questions

Write `questions/<your batch>.yaml` with 8 to 12 question-and-answer pairs. At least half must be split questions: the answer is in one of your confidential documents, and one of your internal documents refers to it.

```yaml
- id: technology-systems-a-01
  question: "What is the recovery time objective for the core deposit platform?"
  answer: "90 minutes."
  answer_doc: tidewater-recovery-plan
  persona_domain: technology               # the confidential domain needed to see answer_doc; use public or internal if not confidential
  reader_doc: tidewater-system-overview    # optional: the internal document that refers to it without the figure
```

## Check your work

```bash
uv run --with pyyaml python checks/check.py --batch <your batch>
```

Fix every error in your batch's documents, facts and questions. Errors in other batches aren't yours; leave them alone.

Don't edit `_data/`, `catalogue/`, `checks/`, the site pages or another batch's files.
