---
layout: default
title: Procedures
nav_order: 7
permalink: /procedures/
---

# Standard operating procedures

The {{ site.data.procedures.size }} standard operating procedures that tell staff exactly how to run a process: who does each step, in which system, with which controls, and what to do when something goes wrong. Each division also has one day-to-day procedure per unit, listed on its [division page]({{ '/divisions/' | relative_url }}).

Where a step depends on a calculation, the procedure links to the [calculation methodology]({{ '/calculations/' | relative_url }}) it applies. Most procedures are internal; security, fraud and investigation playbooks are confidential.

{% for d in site.data.bank.divisions %}
{%- assign items = site.data.procedures | where: "division", d.key %}
{%- if items.size > 0 %}
## {{ d.name }}

| Procedure | Owner | Applies |
|---|---|---|
{%- for p in items %}
{%- assign doc = site.pages | where: "id", p.id | first %}
| {% if doc %}[{{ p.name }}]({{ doc.url | relative_url }}){% else %}{{ p.name }}{% endif %}{% if p.cls == "confidential" %} <span class="cls-badge cls-confidential">confidential</span>{% endif %} | {{ p.owner }} | {% for mid in p.methods %}{% assign m = site.data.methods | where: "id", mid | first %}[{{ m.name }}]({{ '/calculations/' | relative_url }}#{{ mid }}){% unless forloop.last %}<br>{% endunless %}{% endfor %} |
{%- endfor %}
{% endif %}
{% endfor %}
