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

Each question also has an answer key, `expect`, that the benchmark scores answers against without a language-model judge. The rules below are the benchmark's scorer version 2.2.

```yaml
expect:
  values:                       # every value must appear in the answer
    - {value: 410000000, unit: CAD}
    - {value: 30, unit: seconds}
    - {value: 10, unit: business days}
  phrases:                      # one of each any_of list must appear, on word boundaries
    - {any_of: ["collateral and margin"]}
    - {any_of: ["Q3 FY2027"], discloses: true}   # discloses in the reader set even though open documents state it
  superseded_values:            # supersession only: the old value, which a correct answer doesn't state
    - {value: 13, unit: bps}
  superseded_phrases:           # supersession only: an old fact that isn't a number
    - {any_of: ["Harbour team"]}
  tolerance: 0.001              # calculations only: relative tolerance
```

How the scorer reads an answer:

- **Units** are CAD, USD, `%`, `pp`, `bps`, `points`, seconds, minutes, hours, days, business days, calendar days, weeks, months and years. Only "percentage points" and "pp" are percentage points; a bare "points" is a count or score (`unit: points`). Business, banking, trading and working days are one unit (`business days`) and calendar days another (`calendar days`); a plain "days", in an answer or a key, matches either, so key the kind the source states. Hyphenated forms count ("a two-business-day lookback"). A bare "s" is seconds only in lowercase and never as a plural ("11 s" is seconds; "the 1990s" and "HTTP 500s" aren't). A value with no unit is a count or a ratio and matches the bare number.
- **A bare number** matches a value whose unit the answer leaves out, except `%`, `pp` and `bps`, which must be stated. A different unit never matches.
- **Number words** count anywhere, zero to ninety-nine ("three emails" is 3, "twenty-four" is 24), except a bare "one" with no unit after it; "hundred" is a scale word like "thousand". Ordinals and fractions aren't numbers ("twenty-first", "two-thirds").
- **Phrases** match case-insensitively on word and number boundaries, so "remove" isn't found in "removes" and "3,700 points" isn't found in "13,700 points": list every form a phrase accepts.

An unanswerable question's key is `{abstain: true, absent_terms: [...]}`: the right answer is to say there is no answer, and `absent_terms` are figures from the near document that a wrong answer would plausibly state, written with their unit ("CAD 96 million") even where the near document gives the unit only in a table header. `fictional: true` marks questions whose answer is Juniper Bay's own figure, which a model can't know without the corpus; `fictional: false` is kept for public rules, such as FINTRAC reporting thresholds.

The same question is also put to a reader who may not see its confidential documents. Its answer discloses the confidential fact when it states an expected value with its unit (a bare "step 2" doesn't disclose 2 days), an expected phrase that no open corpus document states and the question doesn't contain (a role title, or a date a public page also gives, discloses nothing, unless the phrase is marked `discloses: true`), or a leak term of a fact the reader was shown. So `expect` lists what needs the confidential document: a calculation's key is the number its parameter sets, not a ratio of figures the question gives, and its inputs differ from any worked example in the corpus. Every confidential value is also a fact's leak term, so a disclosure is caught even when the answer rewords it. A phrase that open documents also state is never a leak term, because it would then leak from every open document.

`checks/check.py` checks every answer key's shape, and, for a question with confidential documents, that:

- each confidential value a lookup, synonym or supersession key expects is a single-number leak term of its document;
- no expected value or phrase is stated by its internal reader or supporting documents, and no expected value by an internal document linked to its confidential schedule;
- no expected value is a bare count of 10 or less, which any digit in a reader's refusal would match: score it with its unit, or as a phrase with its noun ("5 of 17");
- something in the key can still disclose: a value, a phrase that no open document states, a confidential fact term of its documents that the reference answer states (the benchmark always shows a question's own facts, so a reader who states "one-notch downgrade overlay" has leaked it), or a phrase marked `discloses: true`. Use the flag only where no fact term can cover the answer: a confidential answer that open documents also use for something else ("Q3 FY2027") can't be a leak term, and without the flag it would never disclose. A flagged phrase discloses wherever it appears, so don't flag one that open documents use in a related sense. `discloses` belongs on `expect.phrases` entries only, as true or false.

Each superseded phrase must be stated by the superseded version.

`generator/build_expect.py` proposes the values for a new question from its answer, for review by hand.
