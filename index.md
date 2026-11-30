---
layout: default
title: Home
nav_order: 1
permalink: /
---

# Juniper Bay corpus
{: .fs-9 }

The document library of a fictional Canadian tier 1 bank: policies, procedures, product sheets, system runbooks, committee minutes, strategy papers and more, across every line of business.
{: .fs-6 .fw-300 }

{: .warning }
Juniper Bay Financial Group is fictional. Its people, figures and documents are illustrative and are not legal or regulatory guidance.

{%- assign docs = site.pages | where_exp: "d", "d.doc_type" -%}
{%- assign pub = docs | where: "classification", "public" -%}
{%- assign int = docs | where: "classification", "internal" -%}

## What's here

| | |
|---|---|
| Documents | **{{ docs.size }}** ({{ pub.size }} public, {{ int.size }} internal, {{ docs.size | minus: pub.size | minus: int.size }} confidential) |
| Divisions | [{{ site.data.bank.divisions.size }}]({{ '/divisions/' | relative_url }}) |
| Systems | [{{ site.data.systems.size }}]({{ '/systems/' | relative_url }}) |
| Products | [{{ site.data.products.size }}]({{ '/products/' | relative_url }}) |
| Policies | [{{ site.data.policies.size }}]({{ '/governance/' | append: '#policies' | relative_url }}) |
| Committees | [{{ site.data.committees.size }}]({{ '/governance/' | append: '#committees' | relative_url }}) |
| Calculation methodologies | [{{ site.data.methods.size }}]({{ '/calculations/' | relative_url }}) |
| Standard operating procedures | [{{ site.data.procedures.size }}]({{ '/procedures/' | relative_url }}) |

## Who it's for

- **Anyone demonstrating enterprise AI retrieval.** A bank-sized corpus where the right answer is one document among a thousand similar ones, and where who's asking changes what they may see.
- **Evaluators.** Every confidential figure is recorded as a fact, and question-and-answer pairs point at the document that holds each answer.
- **Builders of connectors and knowledge graphs.** Documents name the same systems, products, policies, committees and regulations, so there are relationships to find.

## How to read it

- **[Browse by division]({{ '/divisions/' | relative_url }})**, then by classification and document type.
- **Look up a [system]({{ '/systems/' | relative_url }}), [product]({{ '/products/' | relative_url }}), [policy]({{ '/governance/' | append: '#policies' | relative_url }}) or [committee]({{ '/governance/' | append: '#committees' | relative_url }})** to see what Juniper Bay runs and how it's governed.
- **See [how the bank calculates things]({{ '/calculations/' | relative_url }})**, from mortgage payments to the liquidity coverage ratio, and the [standard operating procedures]({{ '/procedures/' | relative_url }}) that apply them.
- **Search** with the box at the top of every page.
- Each document shows its classification, owner, version and the documents it refers to.

Read [Classification]({{ '/classification/' | relative_url }}) first if you plan to load the corpus into an access-controlled system: confidential documents are published here so anyone can read the whole bank, but each one is labelled with the domain that may see it.

## Get the files

Every document is a Markdown file with YAML front matter in [`corpus/<division>/<classification>/`](https://github.com/Intelliware/juniper-bay-corpus/tree/main/corpus). Clone the repository or download a release. [Using it with openCG]({{ '/using-with-opencg/' | relative_url }}) shows how to ingest it with the right classifications.
