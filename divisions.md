---
layout: default
title: Divisions
nav_order: 3
has_children: true
permalink: /divisions/
---

# Divisions

Each division's documents are grouped by classification (public, internal, confidential) and then by type. A division's key is also its confidential domain: its confidential documents are classified `confidential:<key>`.

| Division | Key | Documents |
|---|---|---|
{%- for d in site.data.bank.divisions %}
{%- assign n = site.pages | where: "division", d.key | where_exp: "p", "p.doc_type" %}
| [{{ d.name }}]({{ '/divisions/' | append: d.key | append: '/' | relative_url }}) | `{{ d.key }}` | {{ n.size }} |
{%- endfor %}
