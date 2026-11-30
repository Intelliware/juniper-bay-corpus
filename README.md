# Juniper Bay corpus

A bulk synthetic document corpus for a fictional Canadian financial group, Juniper Bay Financial Group. It's built to demonstrate and evaluate [openCG](https://github.com/Intelliware/opencg) at volume: retrieval that has to find the right document among thousands, a dense knowledge graph, and access control that holds across every classification.

> Juniper Bay Financial Group is fictional. Its people, figures and documents are illustrative and are not legal or regulatory guidance.

**Status:** bootstrap. Only the fact sheet exists so far; the generator, leak checker and first release come next. In openCG this is roadmap item [`add-demo-corpus`](https://github.com/Intelliware/opencg/blob/main/ROADMAP.md#add-demo-corpus).

## How it relates to openCG

openCG ships a small set of hand-written showcase packs (`demo/packs/`, 32 documents) that CI checks on every pull request. This corpus is the large, optional companion:

| | openCG showcase packs | This corpus |
|---|---|---|
| Size | 32 documents | thousands |
| Job | CI fixture: prove the persona split | Demo at scale, evaluation set, connector test content |
| Changes | With openCG code | Versioned releases |
| Loaded by | `make demo-seed` | `make demo-seed CORPUS=juniper-bay@<version>` (planned) |

## Layout

```
facts/facts.yaml      canonical fact sheet: divisions, roles, products, documents and classified facts
generator/            (planned) writes documents from the fact sheet
checks/               (planned) leak checker and consistency checks
corpus/<division>/<classification>/   (planned) generated documents
questions/            (planned) question-and-answer pairs for evaluation
```

## The fact sheet

`facts/facts.yaml` is extracted from openCG's showcase packs, so every generated document agrees with them. The CAD 50,000 wire fraud-review threshold means the same thing everywhere. If the two disagreed, openCG's scripted demo answers would break when both are loaded.

Each fact records:
- a one-sentence statement;
- the classification of the document that states it (`public`, `internal` or `confidential:<wealth|payments|retail>`);
- its source document;
- for confidential facts, the `terms` whose appearance anywhere else counts as a leak.

## The classification rule

**A public or internal document must never state a confidential fact.** It may refer to one ("thresholds are set by the fraud team"), which is exactly what openCG's demo shows: a reader gets the referral, and a persona with the domain role gets the figure. At this volume nobody can review every document by hand, so the leak checker enforces the rule on every release.

## Releases

Each release will be a tagged version with an archive of the corpus and its SHA-256 checksum. openCG pins a version and verifies the checksum before ingesting.

## Contributing

- Everything here is synthetic: no real institutions, people, clients or trademarks.
- Add a figure or rule to `facts/facts.yaml` first, then generate documents from it.
- Never put credentials or real data in this repository.

## Licence

MIT, the same as openCG. See [LICENSE](LICENSE).
