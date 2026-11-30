---
layout: default
title: Products
nav_order: 5
permalink: /products/
---

# Products and services

The {{ site.data.products.size }} products Juniper Bay offers, with their public terms. Products marked *showcase* also appear in [openCG's showcase packs](https://github.com/Intelliware/opencg/tree/main/demo/packs), whose documents hold their product sheets.

{% for d in site.data.bank.divisions %}
{%- assign items = site.data.products | where: "division", d.key %}
{%- if items.size > 0 %}
## {{ d.name }}

| Product | Category | Public terms | Documents |
|---|---|---|---|
{%- for p in items %}
{%- assign sheet_id = p.id | append: "-product-sheet" %}{% assign guide_id = p.id | append: "-operating-guide" %}
{%- assign sheet = site.pages | where: "id", sheet_id | first %}{% assign guide = site.pages | where: "id", guide_id | first %}
| <span id="{{ p.id }}">{{ p.name }}</span>{% if p.showcase %} *showcase*{% endif %} | {{ p.category }} | {{ p.summary }} | {% if sheet %}[Sheet]({{ sheet.url | relative_url }}){% endif %}{% if sheet and guide %} · {% endif %}{% if guide %}[Staff guide]({{ guide.url | relative_url }}){% endif %} |
{%- endfor %}
{% endif %}
{% endfor %}
