---
layout: default
title: Policies and committees
nav_order: 6
permalink: /governance/
---

# Policies and committees

## Policies
{: #policies }

{{ site.data.policies.size }} frameworks, policies and standards. Frameworks are board-approved; policies are approved by a board committee or an executive; standards by their owner.

| Policy | Level | Approved by | Owner division | Drivers |
|---|---|---|---|---|
{%- for p in site.data.policies %}
{%- assign doc = site.pages | where: "id", p.id | first %}
{%- assign d = site.data.bank.divisions | where: "key", p.division | first %}
| {% if doc %}[{{ p.name }}]({{ doc.url | relative_url }}){% else %}{{ p.name }}{% endif %} | {{ p.level }} | {{ p.approver }} | {{ d.name }} | {% for r in p.drivers %}{% assign reg = site.data.regulations.regulations | where: "id", r | first %}{{ reg.name }}{% unless forloop.last %}; {% endunless %}{% endfor %} |
{%- endfor %}

## Committees
{: #committees }

| Committee | Level | Chair | Meets | Terms of reference |
|---|---|---|---|---|
{%- for c in site.data.committees %}
{%- assign tor_id = c.id | append: "-terms-of-reference" %}
{%- assign tor = site.pages | where: "id", tor_id | first %}
| {{ c.name }} | {{ c.level }} | {{ c.chair }} | {{ c.meets }} | {% if tor %}[Read]({{ tor.url | relative_url }}){% endif %} |
{%- endfor %}

## Laws and guidance cited

Documents name these real laws and guidelines but never quote them. Read the source for the actual requirements.

{% for r in site.data.regulations.regulations %}- {{ r.name }}
{% endfor %}
