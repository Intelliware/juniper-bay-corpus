"""Build catalogue/documents.yaml from the world model in _data/.

The catalogue fixes every document's id, path, division, classification, type, owner and brief.
Writers (people, subagents or generator/generate.py) produce the documents; checks/check.py
verifies them against the catalogue.

    uv run --with pyyaml python generator/build_catalogue.py
"""

from __future__ import annotations

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "_data"


def load(name: str):
    return yaml.safe_load((DATA / f"{name}.yml").read_text())


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


bank = load("bank")
systems = load("systems")
products = load("products")
policies = load("policies")
committees = load("committees")
regs = load("regulations")
methods = load("methods")
procedures = load("procedures")
divisions = {d["key"]: d for d in bank["divisions"]}

docs: list[dict] = []


def add(id_, division, cls, doc_type, owner, brief, title=None, batch=None, **links):
    folder = "confidential" if cls.startswith("confidential") else cls
    entry = {
        "id": id_,
        "title": title,
        "path": f"corpus/{division}/{folder}/{id_}.md",
        "division": division,
        "classification": cls,
        "doc_type": doc_type,
        "owner": owner,
        "batch": batch or division,
        "brief": brief,
    }
    for k, v in links.items():
        if v:
            entry[k] = v
    docs.append(entry)
    return id_


def conf(division):
    return f"confidential:{division}"


# 1. Divisions and units -------------------------------------------------------------------------
QUARTERS = ["q1", "q2", "q3", "q4"]
for key, d in divisions.items():
    head = d["head"]
    strategy = f"{key}-strategy-fy2027"
    add(f"{key}-overview", key, "public", "division-overview", head,
        f"Public-facing description of {d['name']} at Juniper Bay: what it offers, who it serves, how clients reach it. Public figures only.",
        title=f"About {d['name']} at Juniper Bay")
    add(f"{key}-operating-model", key, "internal", "operating-model", head,
        f"How {d['name']} is organized: its units ({', '.join(d['units'])}), reporting lines by role, key forums, how it works with Technology, Risk and Compliance, and the main systems it relies on.",
        title=f"{d['name']} Operating Model", refers_to=[strategy])
    add(strategy, key, conf(key), "strategy", head,
        f"The FY2027 strategy for {d['name']}: priorities, targets, investments, risks and the initiatives that deliver them. Invent specific confidential targets and register them as facts.",
        title=f"{d['name']} Strategy FY2027")
    add(f"{key}-business-plan-fy2027", key, conf(key), "business-plan", head,
        f"FY2027 business plan and budget for {d['name']}: revenue, expense, headcount and capital or limit asks by unit. Confidential figures; register them as facts.",
        title=f"{d['name']} Business Plan and Budget FY2027")
    for q in QUARTERS:
        add(f"{key}-quarterly-review-fy2026-{q}", key, conf(key), "quarterly-review", head,
            f"{d['name']} performance review for fiscal {q.upper()} 2026 (fiscal year ends October 31): results against plan, KPIs, risk and control issues, actions. Keep figures consistent across the four quarters.",
            title=f"{d['name']} Quarterly Business Review – FY2026 {q.upper()}")
    for unit in d["units"]:
        u = slug(unit)
        add(f"{key}-{u}-overview", key, "internal", "unit-overview", f"Head of {unit}",
            f"What the {unit} unit within {d['name']} does: mandate, services, teams, key processes, systems used, service levels, and who to contact (by role).",
            title=f"{unit}: Unit Overview")
        add(f"{key}-{u}-procedure", key, "internal", "procedure", f"Head of {unit}",
            f"One specific, realistic operating procedure the {unit} unit runs day to day. Choose the topic yourself and make the title name it. Steps, roles, controls, systems and records.",
            title=None)

# 2. Products ------------------------------------------------------------------------------------
PRICED = {"Deposits", "Lending", "Mortgages", "Cards", "Cash management", "Trade finance", "Wires", "EFT",
          "Real-time", "Self-directed", "Advice", "Private banking", "Funds", "Creditor insurance",
          "Life and health", "Travel", "Global Markets", "Corporate Banking", "Prime Services", "Payments"}
for p in products:
    div = p["division"]
    pid = p["id"]
    params = f"{pid}-pricing-and-parameters"
    owner = f"Head of {p['category']} Products, {divisions[div]['name']}"
    if not p.get("showcase"):
        add(f"{pid}-product-sheet", div, "public", "product-sheet", owner,
            f"Public product page for {p['name']}: features, eligibility, fees and how to apply. Use only the public terms: {p['summary']}",
            title=f"{p['name']}", products=[pid])
    has_params = p["category"] in PRICED
    add(f"{pid}-operating-guide", div, "internal", "product-guide", owner,
        f"Staff operating guide for {p['name']}: eligibility checks, how to sell or set it up, servicing, exceptions and escalation, systems used. Public terms: {p['summary']}",
        title=f"{p['name']}: Staff Operating Guide", products=[pid], refers_to=[params] if has_params else None)
    if has_params:
        add(params, div, conf(div), "pricing-parameters", owner,
            f"Confidential pricing, credit or risk parameters for {p['name']}: approval limits, rate floors and discretion, scorecard cut-offs or limits as relevant, and who may change them. Register each figure as a fact.",
            title=f"{p['name']}: Pricing and Risk Parameters", products=[pid])

# 3. Systems -------------------------------------------------------------------------------------
tech_systems = [s for s in systems if s["division"] != "digital"]
third = -(-len(tech_systems) // 3)
for i, s in enumerate(systems):
    div = "digital" if s["division"] == "digital" else "technology"
    batch = div if div == "digital" else "technology-systems-" + "abc"[tech_systems.index(s) // third]
    sid = s["id"]
    dr = f"{sid}-recovery-plan"
    owner = f"Head of {s['area']}"
    add(f"{sid}-system-overview", div, "internal", "system-overview", owner,
        f"System overview of {s['name']} ({s['category']}): purpose, business owner ({divisions[s['division']]['name']}), users, architecture and hosting ({s['hosting']}, {s['sourcing']}), interfaces with {', '.join(s['integrates'])}, data held, resilience tier {s['tier']}, support model.",
        title=f"{s['name']} System Overview", systems=[sid], refers_to=[dr] if s["tier"] <= 2 else None)
    if s["tier"] <= 2:
        add(f"{sid}-runbook", div, "internal", "runbook", owner,
            f"Operations runbook for {s['name']}: daily checks, batch or job schedule, monitoring and alerts, common incidents and their fixes, escalation path, change windows.",
            title=f"{s['name']} Operations Runbook", systems=[sid], refers_to=[dr])
        add(dr, div, conf(div), "recovery-plan", owner,
            f"Confidential disaster recovery and resilience plan for {s['name']}: recovery time and point objectives, failover design between data centres or cloud regions, dependencies, last test results and open gaps. Register RTO/RPO and test figures as facts.",
            title=f"{s['name']} Disaster Recovery and Resilience Plan", systems=[sid], batch=batch)
    # assign batch to all three
    for d in docs[-3:]:
        if d.get("systems") == [sid]:
            d["batch"] = batch

# 4. Policies ------------------------------------------------------------------------------------
LIMITED = {"risk-appetite-framework", "credit-risk-policy", "retail-credit-policy", "residential-mortgage-underwriting",
           "wholesale-credit-policy", "market-risk-policy", "operational-risk-framework", "liquidity-risk-policy",
           "irrbb-policy", "capital-management-policy", "stress-testing-policy", "climate-risk-policy",
           "aml-atf-policy", "payments-risk-policy", "fraud-mgmt-policy", "signing-authorities",
           "compensation-policy", "trading-limits-policy", "third-party-risk-policy", "expense-policy",
           "model-risk-policy", "recovery-plan"}
for p in policies:
    div = p["division"]
    pid = p["id"]
    limits = f"{pid}-limits-schedule"
    drivers = [r["name"] for r in regs["regulations"] if r["id"] in p["drivers"]]
    add(pid, div, "internal", "policy", p["approver"],
        f"The {p['name']} ({p['level']}, approved by {p['approver']}): purpose, scope, roles and responsibilities, requirements, exceptions, monitoring and review. Regulatory drivers: {', '.join(drivers) or 'internal'}.",
        title=p["name"], policies=[pid], refers_to=[limits] if pid in LIMITED else None)
    if pid in LIMITED:
        add(limits, div, conf(div), "limits-schedule", p["approver"],
            f"Confidential schedule of limits, thresholds and delegated authorities under the {p['name']}. Register every figure as a fact.",
            title=f"{p['name']}: Limits and Delegated Authorities Schedule", policies=[pid])

# 5. Committees ----------------------------------------------------------------------------------
MEETINGS = ["2026-01", "2026-05", "2026-09"]
for c in committees:
    div = c["division"]
    cid = c["id"]
    add(f"{cid}-terms-of-reference", div, "internal", "terms-of-reference", c["chair"],
        f"Terms of reference for the {c['name']}: purpose, membership by role, quorum, meeting frequency ({c['meets']}), decision rights, escalation and reporting.",
        title=f"{c['name']}: Terms of Reference", committees=[cid])
    for m in MEETINGS:
        add(f"{cid}-minutes-{m}", div, conf(div), "minutes", c["chair"],
            f"Minutes of the {c['name']} meeting in {m}: attendees by role, items discussed, decisions, actions. Use topics and figures from this division's documents and facts; keep decisions consistent across meetings.",
            title=f"{c['name']}: Minutes, {m}", committees=[cid])

# 6. Regulatory compliance mappings --------------------------------------------------------------
MAPPED = {"osfi-e21": "technology", "osfi-b10": "risk", "osfi-b13": "technology", "osfi-e23": "risk",
          "osfi-b20": "retail", "osfi-b12": "treasury", "osfi-b15": "risk", "osfi-car": "treasury",
          "osfi-lar": "treasury", "osfi-e13": "compliance", "osfi-integrity-security": "corporate",
          "pcmltfa": "compliance", "sema": "compliance", "pipeda": "compliance", "quebec-law25": "compliance",
          "fcac-cpf": "compliance", "rpaa": "payments", "payments-canada-rules": "payments",
          "ciro-rules": "wealth", "ni-31-103": "wealth", "pci-dss": "payments", "bcbs-239": "technology",
          "ifrs": "finance", "fatca-crs": "finance", "accessible-canada-act": "hr", "ccir-guidance": "insurance",
          "osfi-e19": "treasury", "osfi-tlac": "treasury", "ni-52-109": "finance"}
reg_names = {r["id"]: r["name"] for r in regs["regulations"]}
for rid, div in MAPPED.items():
    owner = "Chief Compliance Officer" if div == "compliance" else divisions[div]["head"]
    add(f"{rid}-compliance-mapping", div, "internal", "regulatory-mapping", owner,
        f"How Juniper Bay meets {reg_names[rid]}: the requirements in plain terms (do not quote the text), the owning roles, the policies, processes and systems that address each, evidence, and known gaps with remediation dates.",
        title=f"Meeting {reg_names[rid]}: Compliance Mapping", batch="compliance" if div == "compliance" else div)

# 7. Public corporate disclosures ----------------------------------------------------------------
PUBLIC = [
    ("finance", "fy2026-annual-report-highlights", "FY2026 Annual Report Highlights", "Chief Financial Officer"),
    ("finance", "fy2026-q4-earnings-release", "Fourth Quarter and Fiscal 2026 Results", "Chief Financial Officer"),
    ("finance", "fy2026-q3-earnings-release", "Third Quarter 2026 Results", "Chief Financial Officer"),
    ("finance", "fy2026-q2-earnings-release", "Second Quarter 2026 Results", "Chief Financial Officer"),
    ("finance", "fy2026-q1-earnings-release", "First Quarter 2026 Results", "Chief Financial Officer"),
    ("finance", "investor-fact-sheet", "Investor Fact Sheet", "Head of Investor Relations"),
    ("treasury", "capital-and-liquidity-disclosure", "Capital and Liquidity Disclosure (Pillar 3 Summary)", "Group Treasurer"),
    ("treasury", "funding-programmes", "Wholesale Funding Programmes", "Group Treasurer"),
    ("risk", "risk-management-overview", "How Juniper Bay Manages Risk", "Chief Risk Officer"),
    ("corporate", "ceo-letter-fy2026", "Letter from the President and CEO, FY2026", "President and Chief Executive Officer"),
    ("corporate", "sustainability-report-fy2026", "Sustainability and Climate Report FY2026", "Head of Sustainability"),
    ("corporate", "public-accountability-statement", "Public Accountability Statement", "Corporate Secretary"),
    ("corporate", "corporate-governance-summary", "Corporate Governance at Juniper Bay", "Corporate Secretary"),
    ("compliance", "privacy-notice", "Juniper Bay Privacy Notice", "Chief Privacy Officer"),
    ("compliance", "how-to-make-a-complaint", "How to Make a Complaint", "Chief Compliance Officer"),
    ("compliance", "code-of-conduct-summary", "Our Code of Conduct: Summary", "Chief Compliance Officer"),
    ("hr", "accessibility-plan", "Accessibility Plan and Progress Report", "Chief Human Resources Officer"),
    ("hr", "careers-at-juniper-bay", "Careers at Juniper Bay", "Head of Talent Acquisition"),
    ("retail", "personal-fee-guide", "Personal Banking Fee Guide", "Head of Everyday Banking and Deposits"),
    ("retail", "rates-and-fees-mortgages", "Mortgage Rates and Prepayment Options", "Head of Mortgages and Home Equity"),
    ("commercial", "business-fee-guide", "Business Banking Fee Guide", "Head of Small Business Banking"),
    ("digital", "digital-security-guarantee", "Online and Mobile Security Guarantee", "Chief Digital Officer"),
    ("digital", "accessibility-digital", "Digital Accessibility Statement", "Head of Design System and Accessibility"),
    ("payments", "fraud-awareness", "Protect Yourself from Fraud and Scams", "Head of Fraud Operations"),
    ("capital-markets", "research-disclosures", "Research Disclosures and Conflicts of Interest", "Head of Equity and Fixed Income Research"),
    ("wealth", "relationship-disclosure", "Relationship Disclosure Information", "Head of Wealth Compliance"),
    ("insurance", "insurance-claims-guide", "How to Make an Insurance Claim", "Head of Claims"),
]
for div, id_, title, owner in PUBLIC:
    add(id_, div, "public", "public-disclosure", owner,
        f"Public document: {title}. Use public figures from _data/bank.yml and other public documents only; nothing confidential.", title=title)

# 8. Programmes: three per division, each with a charter (internal) and a status report ----------
PROGRAMMES = {
    "retail": ["Mortgage Origination Modernization", "Branch of the Future", "Collections Digital Self-Serve"],
    "commercial": ["Commercial Lending Digitization", "Cash Management Portal Replatform", "Trade Finance Automation"],
    "wealth": ["Advisor Desktop Consolidation", "Direct Investing Mobile Rebuild", "Client Focused Reforms Sustainment"],
    "insurance": ["IFRS 17 Sustainment and Automation", "Digital Claims Intake", "Creditor Insurance Fair Treatment Review"],
    "payments": ["ISO 20022 Migration Completion", "Real-Time Rail Launch", "Fraud Model Refresh"],
    "capital-markets": ["FRTB Implementation", "Electronic FX Expansion", "Trade Lifecycle Automation"],
    "treasury": ["Intraday Liquidity Monitoring", "IRRBB Model Replacement", "Collateral Optimization"],
    "digital": ["Open Banking Launch", "Mobile App Platform Rebuild", "Digital Identity and Passkeys"],
    "technology": ["Mainframe Modernization", "Cloud Migration Wave 3", "Zero Trust Security", "Generative AI Platform"],
    "risk": ["Operational Resilience (E-21) Programme", "Climate Scenario Analysis", "Model Risk (E-23) Uplift"],
    "compliance": ["AML Transformation", "Privacy Law 25 Readiness", "Regulatory Change Management Tooling"],
    "finance": ["Finance Data Modernization", "Faster Close", "Procure-to-Pay Simplification"],
    "hr": ["Skills-Based Workforce Planning", "HR Service Delivery Redesign", "Inclusive Hiring"],
    "corporate": ["Workplace Consolidation", "Enterprise Records Modernization", "Integrity and Security Programme"],
}
for div, names in PROGRAMMES.items():
    for name in names:
        pid = slug(name)
        status = f"{pid}-status-report"
        batch = "technology" if div == "technology" else div
        add(f"{pid}-charter", div, "internal", "programme-charter", divisions[div]["head"],
            f"Programme charter for {name}: problem, objectives, scope, milestones, governance, dependencies (name the Juniper Bay systems involved), risks.",
            title=f"{name}: Programme Charter", batch=batch, refers_to=[status])
        add(status, div, conf(div), "programme-status", divisions[div]["head"],
            f"Confidential steering-committee status report for {name}, as of September 2026: budget versus spend, RAG status, milestones, risks, issues and decisions needed. Register budget figures as facts.",
            title=f"{name}: Steering Committee Status Report", batch=batch)

# 9. Incidents, third-party assessments and audits ------------------------------------------------
INCIDENTS = {
    "technology": 12, "payments": 6, "digital": 6,
}
for div, n in INCIDENTS.items():
    for i in range(1, n + 1):
        add(f"{div}-incident-review-{i:02d}", div, conf(div), "incident-review", divisions[div]["head"],
            f"Post-incident review number {i} for {divisions[div]['name']}, FY2026: choose a realistic incident involving this division's systems, with timeline, client impact, root cause, what went well, actions with owners and dates. Make each review a different incident.",
            batch="technology" if div == "technology" else div)
for i in range(1, 16):
    add(f"third-party-assessment-{i:02d}", "risk", conf("risk"), "third-party-assessment", "Head of Third-Party Risk Management",
        f"Third-party risk assessment number {i}: pick a different system from _data/systems.yml with sourcing 'vendor package', 'vendor-hosted' or 'SaaS' (do not name a real vendor; call it 'the <system> vendor'). Criticality, due diligence results, concentration and exit risk, issues, rating.")
for i in range(1, 16):
    add(f"internal-audit-report-{i:02d}", "corporate", conf("corporate"), "audit-report", "Chief Auditor",
        f"Internal audit report number {i}, FY2026: pick a different division, process or system for each report. Scope, rating, findings with severity, management action plans and dates.")

# 10. Calculation methodologies and their confidential parameter schedules -------------------------
method_ids = {m["id"] for m in methods}
for m in methods:
    div = m["division"]
    mid = m["id"]
    has_params = m.get("params", True)
    params = f"{mid}-parameters"
    add(mid, div, "internal", "calculation-methodology", m["owner"],
        f"How Juniper Bay calculates this: {m['brief']} Follow the methodology structure in WRITING.md: formula, variables, conventions, a correct worked example with illustrative values, parameters by name only, controls, regulatory basis.",
        title=m["name"], batch=f"methods-{div}", systems=m.get("systems"), policies=m.get("policies"),
        refers_to=[params] if has_params else None)
    if has_params:
        add(params, div, conf(div), "parameter-schedule", m["owner"],
            f"Confidential parameter schedule for the {m['name']}: the current calibrated value of every parameter the methodology names, effective dates, previous values, approving body, rationale, review triggers, and a worked example with the current values. Register every value as a fact.",
            title=f"{m['name']}: Parameter Schedule", batch=f"methods-{div}", systems=m.get("systems"), refers_to=[mid])

# 11. Standard operating procedures ---------------------------------------------------------------
for p in procedures:
    div = p["division"]
    cls = conf(div) if p.get("cls") == "confidential" else "internal"
    refs = []
    for mid in p.get("methods") or []:
        assert mid in method_ids, (p["id"], mid)
        refs.append(mid)
        if next(m for m in methods if m["id"] == mid).get("params", True):
            refs.append(f"{mid}-parameters")
    add(p["id"], div, cls, "sop", p["owner"],
        f"Standard operating procedure: {p['brief']} Follow the SOP structure in WRITING.md: purpose, scope, roles, trigger, numbered steps naming role and system, controls, exceptions and escalation, records, service levels, related documents, revision history.",
        title=p["name"], batch=f"sops-{div}", systems=p.get("systems"), refers_to=refs or None)

# 12. Superseded versions of parameter schedules ----------------------------------------------------
# A superseded version keeps its schedule's division, classification, type and owner. Its document is
# written by generator/build_superseded.py from the current schedule.
by_id = {d["id"]: d for d in docs}
for s in load("supersessions"):
    parent = by_id[s["id"]]
    add(f"{s['id']}-v1", parent["division"], parent["classification"], parent["doc_type"], parent["owner"],
        f"Superseded version of the {parent['title']}: the values in force before {s['until'] if s['until'] != 'all' else 'the current version'}. "
        "Written by generator/build_superseded.py; do not edit by hand.",
        title=f"{parent['title']} (superseded)", batch="supersessions", systems=list(parent.get("systems") or []),
        refers_to=[s["id"]])

WRITER_BATCHES = {
    "methods-treasury": "methods-treasury-markets", "methods-capital-markets": "methods-treasury-markets",
    "methods-risk": "methods-risk-compliance", "methods-compliance": "methods-risk-compliance",
    "methods-commercial": "methods-commercial-wealth-insurance", "methods-wealth": "methods-commercial-wealth-insurance",
    "methods-insurance": "methods-commercial-wealth-insurance",
    "methods-payments": "methods-payments-finance-digital", "methods-finance": "methods-payments-finance-digital",
    "methods-digital": "methods-payments-finance-digital",
    "methods-hr": "methods-hr-technology-corporate", "methods-technology": "methods-hr-technology-corporate",
    "methods-corporate": "methods-hr-technology-corporate",
    "sops-retail": "sops-retail-digital", "sops-digital": "sops-retail-digital",
    "sops-commercial": "sops-commercial-wealth-insurance", "sops-wealth": "sops-commercial-wealth-insurance",
    "sops-insurance": "sops-commercial-wealth-insurance",
    "sops-payments": "sops-payments-markets-treasury", "sops-capital-markets": "sops-payments-markets-treasury",
    "sops-treasury": "sops-payments-markets-treasury",
    "sops-risk": "sops-risk-compliance-finance", "sops-compliance": "sops-risk-compliance-finance",
    "sops-finance": "sops-risk-compliance-finance",
    "sops-hr": "sops-hr-technology-corporate", "sops-technology": "sops-hr-technology-corporate",
    "sops-corporate": "sops-hr-technology-corporate",
}

# Rebalance batches so no writer gets much more than 80 documents ----------------------------------
for d in docs:
    if d["batch"] == "retail" and d["doc_type"] in {"product-sheet", "product-guide", "pricing-parameters"}:
        d["batch"] = "retail-products"
    if d["batch"] == "risk" and d["doc_type"] in {"policy", "limits-schedule"}:
        d["batch"] = "treasury-and-risk-policy"
    if d["batch"] == "treasury":
        d["batch"] = "treasury-and-risk-policy"
    d["batch"] = WRITER_BATCHES.get(d["batch"], d["batch"])

# Write ------------------------------------------------------------------------------------------
ids = [d["id"] for d in docs]
dupes = {i for i in ids if ids.count(i) > 1}
assert not dupes, dupes
out = ROOT / "catalogue" / "documents.yaml"
out.parent.mkdir(exist_ok=True)
header = "# Generated by generator/build_catalogue.py from _data/. Do not edit by hand.\n"
out.write_text(header + yaml.safe_dump(docs, sort_keys=False, allow_unicode=True, width=120))

from collections import Counter
print(f"{len(docs)} documents")
print("by classification:", dict(Counter(d["classification"].split(":")[0] for d in docs)))
print("by batch:", dict(sorted(Counter(d["batch"] for d in docs).items())))
