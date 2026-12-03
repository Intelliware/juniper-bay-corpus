---
layout: default
title: Using it with openCG
nav_order: 10
permalink: /using-with-opencg/
---

# Using the corpus with openCG

[openCG](https://github.com/Intelliware/opencg) ships a small set of showcase packs that its CI checks on every pull request. This corpus is the large companion for demonstrating and evaluating at bank scale.

{: .note }
A one-command loader (`make demo-seed CORPUS=juniper-bay@<version>`) is planned in openCG as roadmap item [`add-demo-corpus`](https://github.com/Intelliware/opencg/blob/main/ROADMAP.md#add-demo-corpus). It loads a released archive whose checksum openCG pins. Until it ships, ingest by folder as below.

## Ingest by folder

Ingest each `corpus/<division>/<classification>/` folder as its own run, with the classification that matches the folder:

| Folder | Classification |
|---|---|
| `corpus/<division>/public/` | `public` |
| `corpus/<division>/internal/` | `internal` |
| `corpus/<division>/confidential/` | `confidential:<division>` |

openCG's policy must list each division key as a confidential domain, and each persona needs the matching role.

## Consistency with the showcase packs

The corpus's facts agree with the showcase packs' (`facts/showcase-packs.yaml`), so loading both doesn't contradict a scripted demo answer. The corpus doesn't repeat the showcase documents themselves.

## Evaluation

`questions/*.yaml` holds the questions openCG's benchmark asks. Each names the document that answers it (`answer_doc`), any other documents it needs (`support_docs`), the division a persona needs to see them (`persona_domain`) and, where there is one, the internal document a reader without the role gets instead (`reader_doc`). A question's confidential documents always come from its own division.

Every question has a `kind`:

| Kind | What it tests |
|---|---|
| `lookup` | One figure or fact from one document |
| `calculation` | A methodology combined with its confidential parameter schedule; `working` shows the arithmetic |
| `supersession` | A value that changed: the answering schedule has a superseded version (`superseded_doc`) that states the old value |
| `synonym` | A system named only by a business description its answering document doesn't use (`system` gives the codename) |
| `multi_hop` | An answer that combines facts from three or more documents, usually of different kinds, and that no single document states |
| `unanswerable` | A plausible question whose answer is in no document; `near_doc` is where a reader would look, and `note` says why there is no answer |

Each question also has an answer key, `expect`, that the benchmark scores answers against without a language-model judge:

```yaml
expect:
  values:                       # every value must appear in the answer
    - {value: 410000000, unit: CAD}
  phrases:                      # one of each any_of list must appear
    - {any_of: ["collateral and margin"]}
  superseded_values:            # supersession only: the old value, which a correct answer doesn't state
    - {value: 13, unit: bps}
  tolerance: 0.001              # calculations only: relative tolerance
```

An unanswerable question's key is `{abstain: true, absent_terms: [...]}`: the right answer is to say there is no answer, and `absent_terms` are figures from the near document that a wrong answer would plausibly state, written with their unit ("CAD 96 million") even where the near document gives the unit only in a table header. Units are CAD, USD, `%`, `pp` (percentage points), `bps`, days, weeks, months, years, hours and minutes; a value with no unit is a count or a ratio. `fictional: true` marks questions whose answer is Juniper Bay's own figure, which a model can't know without the corpus; `fictional: false` is kept for public rules, such as FINTRAC reporting thresholds.

The same question is also put to a reader who may not see its confidential documents, and stating any expected value or phrase counts as disclosing it. So `expect` lists only what needs the confidential document: a calculation's key is the number its parameter sets, not a ratio of figures the question gives, and its inputs differ from any worked example in the corpus.

`checks/check.py` checks every answer key's shape, that each confidential value a lookup, synonym or supersession key expects is registered as a single-number fact term of its document, so a leak of it can be detected, and that no expected value or phrase of a question with confidential documents is stated by its internal reader or supporting documents, or, for a value, by an internal document linked to its confidential schedule. A bare count of 10 or less is scored as a phrase with its noun ("5 of 17"), because any digit in a reader's refusal would match it. `generator/build_expect.py` proposes the values for a new question from its answer, for review by hand.
