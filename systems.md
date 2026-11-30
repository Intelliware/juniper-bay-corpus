---
layout: default
title: Systems
nav_order: 4
permalink: /systems/
---

# Systems inventory

The {{ site.data.systems.size }} applications and platforms Juniper Bay runs. Names are fictional and vendors are not named. Tier 1 systems are critical; their recovery targets are in confidential recovery plans.

{%- assign categories = site.data.systems | group_by: "category" | sort: "name" %}
{% for c in categories %}
## {{ c.name }}

{% for s in c.items %}
### {{ s.name }}
{: #{{ s.id }} }
{%- assign owner = site.data.bank.divisions | where: "key", s.division | first %}
{%- assign ov = s.id | append: "-system-overview" %}
{%- assign overview = site.pages | where: "id", ov | first %}

{{ s.summary }}

**Owner:** {{ owner.name }} · **Run by:** {{ s.area }} · **Tier:** {{ s.tier }} · **Hosting:** {{ s.hosting }} · **Sourcing:** {{ s.sourcing }}{% if overview %} · [System overview]({{ overview.url | relative_url }}){% endif %}

**Connects to:** {% for i in s.integrates %}{% assign t = site.data.systems | where: "id", i | first %}[{{ t.name }}](#{{ i }}){% unless forloop.last %}, {% endunless %}{% endfor %}
{% endfor %}
{% endfor %}
