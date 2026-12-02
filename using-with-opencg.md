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

`questions/*.yaml` holds question-and-answer pairs. Each names the document that answers it (`answer_doc`), the domain a persona needs to see it (`persona_domain`) and, where there is one, the internal document a reader without the role gets instead (`reader_doc`).
