---
layout: default
title: Calculations
nav_order: 6
permalink: /calculations/
---

# How Juniper Bay calculates things

The {{ site.data.methods.size }} calculation methodologies the bank uses, from mortgage payments and card interest to liquidity, capital and expected credit loss. Each methodology is an internal document with the formula, its variables, conventions such as day count and rounding, and a worked example with illustrative values.

The bank's calibrated values (rates, limits, thresholds, weights) aren't in the methodology. They're in a confidential **parameter schedule** for that methodology, so a reader without the division's role sees how the number is calculated but not the bank's settings. Methods that use only public or market-convention values have no schedule.

The benchmark's calculation questions each combine a methodology with its parameter schedule. A question is scored on the number the confidential parameters set, with its unit, within a relative tolerance that accepts the rounding the documents use; a bare "points" is a count, and only "percentage points" or "pp" are percentage points. Its inputs differ from the worked examples, so the answer can't be copied from a document. The full answer-key rules are in [Using it with openCG]({{ '/using-with-opencg/' | relative_url }}).

{: .note }
The methods describe real Canadian practice as of late 2026, but Juniper Bay is fictional. Nothing here is financial, legal or regulatory guidance.

{% for d in site.data.bank.divisions %}
{%- assign items = site.data.methods | where: "division", d.key %}
{%- if items.size > 0 %}
## {{ d.name }}

| Methodology | Owner | Parameters |
|---|---|---|
{%- for m in items %}
{%- assign doc = site.pages | where: "id", m.id | first %}
{%- assign pid = m.id | append: "-parameters" %}{% assign params = site.pages | where: "id", pid | first %}
| <span id="{{ m.id }}"></span>{% if doc %}[{{ m.name }}]({{ doc.url | relative_url }}){% else %}{{ m.name }}{% endif %} | {{ m.owner }} | {% if params %}[Schedule]({{ params.url | relative_url }}) <span class="cls-badge cls-confidential">confidential</span>{% elsif m.params == false %}Public values only{% endif %} |
{%- endfor %}
{% endif %}
{% endfor %}
