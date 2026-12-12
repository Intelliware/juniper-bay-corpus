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

## Consistency with what already exists

The corpus already has 1,170 documents and their facts. Before you set a value in a parameter schedule or an SOP:

- **Search `facts/*.yaml` and the division's existing documents** (`grep -ri "<topic>" facts corpus/<division>`). If a value already exists, for example a mortgage special rate in a product's *Pricing and Risk Parameters* or a limit in a *Limits and Delegated Authorities Schedule*, use the same value and refer to that document. Don't register a second fact for a value already registered.
- Methodologies describe how; product pricing documents and limits schedules may already hold some of the numbers. Link them with `refers_to` and `related`.
- Respect public facts in `_data/bank.yml` and public documents (CET1 13.2%, for example).
- The research notes in `generator/research/` describe real Canadian practice in late 2026, with sources. Use them for formulas, conventions and public regulatory values; treat their "typical ranges" as guidance for inventing Juniper Bay's confidential values.

## Calculation methodologies and parameter schedules

A **calculation methodology** (`doc_type: calculation-methodology`, internal) explains how the bank calculates one thing. Use these sections:

1. **Purpose and scope**: what is calculated, for which products, portfolios or reports, and who relies on the result.
2. **Formula**: in a fenced `text` block, in plain notation anyone can read, for example `Payment = P × r / (1 − (1 + r)^−n)`. Break long methods into numbered steps, one formula each. No LaTeX.
3. **Variables**: a table of each symbol, its meaning, units and the system it comes from (names from `_data/systems.yml`).
4. **Conventions**: day count, compounding, rounding, timing (end of day, month end), currencies, and what happens at the edges (leap years, holidays, zero or negative values).
5. **Worked example**: an illustrative calculation with round inputs, labelled "illustrative values, not current parameters". **Compute every number with Python before you write it**; the result must be correct to the stated rounding.
6. **Parameters**: name each calibrated parameter and say where its value lives: "Current values are in the *<Name>: Parameter Schedule*." Never state the calibrated value.
7. **Controls and governance**: who owns the method, who may change it, validation (Model Risk Management for models, under the Model Risk Policy), reconciliations, monitoring.
8. **Regulatory basis**: real laws and guidelines by name, described in your own words.
9. **Related documents**: the procedures, policies and systems that use it, by catalogue title.

Describe real-world methods accurately: use the research notes in `generator/research/`. Where Canadian practice or regulation sets a value publicly (the 21-day card grace period, the CAD 10,000 reporting threshold, semi-annual mortgage compounding), state it as public and don't register it as a fact.

A **parameter schedule** (`doc_type: parameter-schedule`, confidential) holds the bank's current calibrated values for one methodology: a table of parameter, current value, effective date, previous value, approving body and rationale; the review triggers; and one worked example using the current values. Register every calibrated value as a fact, with distinctive figures as above.

## Standard operating procedures

A **standard operating procedure** (`doc_type: sop`) tells staff exactly how to run one process. Use these sections:

1. **Purpose** and **Scope** (in and out).
2. **Roles**: a table of each role and what it does (responsible, approves, consulted, informed).
3. **Trigger and frequency**: what starts it and when it runs (daily by 07:30 ET, at month end, on alert).
4. **Before you start**: access, inputs, reports and systems needed.
5. **Procedure**: numbered steps, one action each, naming the role and the system. Sub-steps for branches ("If the match score is at or above the review threshold…").
6. **Controls**: maker-checker, reconciliations, sign-offs and the evidence each leaves.
7. **Exceptions and escalation**: what counts as an exception, who decides, the escalation path by role and time limit.
8. **Records**: what is kept, where and for how long (refer to the Records Retention Standard).
9. **Service levels and measures**: the targets the process is measured on.
10. **Related documents** by catalogue title, then a **Revision history** table (version, date, change, approved by role).

Where a step uses a threshold, limit or tolerance that is confidential, name the parameter and refer to the confidential schedule that holds it. An SOP classified confidential (security, fraud and investigation playbooks) may state its own thresholds; register them as facts.

## Calculation questions

Batches that write methodologies add **calculation questions**: the reader must combine the internal methodology with the confidential parameter schedule and compute the answer. Add `kind: calculation`, the documents needed in `support_docs`, and the `working` (the arithmetic, verified in Python):

```yaml
- id: methods-retail-03
  kind: calculation
  question: "What is the monthly payment on a CAD 400,000 five-year fixed mortgage at the current special rate, amortized over 25 years?"
  answer: "CAD 2,256.34."
  answer_doc: mortgage-rate-pricing-parameters
  support_docs: [mortgage-payment-calculation]
  persona_domain: retail
  working: "Rate 4.69% compounded semi-annually; monthly rate = (1 + 0.0469/2)^(1/6) − 1 = 0.00387068; n = 300; payment = 400000 × 0.00387068 / (1 − 1.00387068^−300) = 2,256.34."
```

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

Every question also needs a `kind` and an answer key, `expect`, in the shapes described in *Using it with openCG* (`using-with-opencg.md`). Run `generator/build_expect.py` to propose the key from your answers, then review each one: keep only the values the question asks for, add `phrases` for facts that aren't numbers, and set `fictional`.

## Check your work

```bash
uv run --with pyyaml python checks/check.py --batch <your batch>
```

Fix every error in your batch's documents, facts and questions. Errors in other batches aren't yours; leave them alone.

Don't edit `_data/`, `catalogue/`, `checks/`, the site pages or another batch's files.
