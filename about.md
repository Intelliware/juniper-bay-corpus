---
layout: default
title: About the bank
nav_order: 2
permalink: /about/
---

# About Juniper Bay Financial Group
{%- assign b = site.data.bank %}

{{ b.name }} is a fictional Canadian bank, headquartered in {{ b.headquarters }} and founded in {{ b.founded }}. Its fiscal year ends {{ b.fiscal_year_end }}.

{: .warning }
{{ b.disclaimer }}

## At a glance

| | |
|---|---|
| Total assets | {{ b.public_profile.total_assets }} |
| Clients | {{ b.public_profile.clients }} |
| Employees | {{ b.public_profile.employees }} |
| Branches | {{ b.public_profile.branches }} |
| ATMs | {{ b.public_profile.atms }} |
| Footprint | {{ b.public_profile.countries }} |
| CET1 ratio (reported) | {{ b.public_profile.cet1_ratio_reported }} |
| Ratings | {{ b.public_profile.credit_rating_note }} |
| Status | {{ b.public_profile.dsib }} |
| Listing | {{ b.public_profile.listed }} |

## Legal entities

| Entity | Role |
|---|---|
{%- for e in b.entities %}
| {{ e.name }} | {{ e.role }} |
{%- endfor %}

## Divisions

| Division | Led by | Summary |
|---|---|---|
{%- for d in b.divisions %}
| [{{ d.name }}]({{ '/divisions/' | append: d.key | append: '/' | relative_url }}) | {{ d.head }} | {{ d.summary }} |
{%- endfor %}

## Executive roles

Documents name people by role only. There are no named individuals in the corpus.

| Role | Division |
|---|---|
{%- for x in b.executives %}
{%- assign d = b.divisions | where: "key", x.division | first %}
| {{ x.role }} | {{ d.name }} |
{%- endfor %}

## Regulators

{% for r in site.data.regulations.regulators %}- {{ r.name }}
{% endfor %}
