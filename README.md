# Juniper Bay corpus

The document library of a fictional Canadian tier 1 bank, Juniper Bay Financial Group: 1,549 policies, standard operating procedures, calculation methodologies, product sheets, system runbooks, recovery plans, committee minutes, strategy papers, audit reports and public disclosures across 14 divisions. It's built to demonstrate and evaluate enterprise AI retrieval, such as [openCG](https://github.com/Intelliware/opencg), at bank scale.

**Read it online:** https://intelliware.github.io/juniper-bay-corpus/

> Juniper Bay Financial Group is fictional. Its people, figures and documents are illustrative and are not legal or regulatory guidance.

## What's in it

| | |
|---|---|
| Documents | 1,549: 101 public, 910 internal, 538 confidential, including 25 superseded versions of parameter schedules |
| Divisions | Personal Banking, Business and Commercial Banking, Wealth Management, Insurance, Payments, Capital Markets, Corporate Treasury, Digital Banking, Technology and Operations, Risk, Compliance, Finance, Human Resources, Corporate Office |
| World model | 102 systems, 92 products, 68 policies, 25 committees, 97 calculation methodologies, 167 standard operating procedures, the real regulators and laws documents cite |
| How the bank calculates | Each methodology is internal: formula, variables, conventions and a worked example. The bank's calibrated values are in 90 confidential parameter schedules |
| Facts | 2,189 facts (136 mirrored from openCG), with 2,983 leak terms |
| Questions | 618 benchmark questions, each with an answer key: 293 lookups, 100 calculations that combine a methodology with its confidential parameters, 47 that ask for a value a superseded document gets wrong, 43 that name a system only by a business description, 33 that combine three or more documents, and 102 with no answer in the corpus. Most answers are confidential, and an internal document refers to them |

People appear by role only. Systems, vendors and products are fictional or unnamed. Real regulators and laws are named but never quoted.

## Layout

```
corpus/<division>/<public|internal|confidential>/<id>.md   the documents (Markdown + YAML front matter)
_data/                 the world model: bank, systems, products, policies, committees, regulations
catalogue/documents.yaml   every document's id, path, classification, type, owner and brief (generated)
facts/<batch>.yaml     confidential facts and their leak terms; showcase-packs.yaml mirrors openCG's packs
questions/<batch>.yaml benchmark questions and their answer keys (see Using it with openCG)
checks/check.py        catalogue, front matter, leak and banned-name checks
checks/build_release.py  the reproducible release archive
generator/             build_catalogue.py, WRITING.md (the writing rules), list_batch.py, generate.py,
                       build_expect.py (proposes answer keys), build_superseded.py (superseded versions),
                       research/ (sourced notes on real Canadian practice the methods are based on)
*.md, _layouts/        the Jekyll site (just-the-docs theme)
```

## Classification

Every document in `corpus/<division>/confidential/` is `confidential:<division>`. **A public or internal document never states a confidential fact**; it refers to the confidential document by title. `checks/check.py` enforces this with each fact's leak terms. A term found in another division's confidential document is a warning, because it's usually a coincidental figure.

## Working on it

```bash
uv run --with pyyaml python checks/check.py              # the whole corpus
uv run --with pyyaml python generator/build_catalogue.py # after changing _data/
uv run --with pyyaml python generator/build_superseded.py # then, to rewrite the superseded versions
docker run --rm -p 4000:4000 -v "$PWD":/site -w /site ruby:3.3 \
  bash -c "bundle install && bundle exec jekyll serve --host 0.0.0.0"   # site at localhost:4000/juniper-bay-corpus/
```

To add documents: change `_data/` or `generator/build_catalogue.py`, rebuild the catalogue, then write the new entries following `generator/WRITING.md`, by hand, with a coding agent, or with `generator/generate.py` (Claude API; needs a key). Register every confidential figure as a fact and run the checks.

The corpus was written by Claude subagents, one per batch, following `generator/WRITING.md`. The methodologies and procedures are based on the research notes in `generator/research/`, which cite their sources and flag what couldn't be verified.

## Releases

Each release is a reproducible archive, `juniper-bay-corpus-<version>.tar.gz`, with `corpus/`, `questions/`, `facts/`, `catalogue/` and the licence, plus its SHA-256. Pushing a `v<major>.<minor>.<patch>` tag runs the checks, builds the archive and publishes the release. To build one locally:

```bash
python3 checks/build_release.py 1.0.0    # writes dist/juniper-bay-corpus-1.0.0.tar.gz and .sha256
```

Pin a release by its checksum, not by the tag: openCG lists the versions it can load with their checksums.

## Using it with openCG

Ingest each `corpus/<division>/<classification>/` folder as its own run with the matching classification. openCG roadmap item [`add-demo-corpus`](https://github.com/Intelliware/opencg/blob/main/ROADMAP.md#add-demo-corpus) adds a one-command loader. See [Using it with openCG](https://intelliware.github.io/juniper-bay-corpus/using-with-opencg/).

## Contributing

- Everything stays synthetic: no real institutions, people, clients, vendors or card networks.
- Never put credentials or real data in this repository.
- Pull requests must pass `checks/check.py` and the site build.

## Licence

MIT. See [LICENSE](LICENSE).
