---
title: "Navigator Fund Services System Overview"
id: "fund-admin-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Operations Centres"
version: "1.2"
effective: 2026-06-10
review: 2027-06-11
summary: "What Navigator Fund Services does (asset management), how it is built and run, and which systems it connects to."
systems: ["fund-admin", "galleon", "ballast", "anchor"]
products: ["jb-mutual-funds", "jb-etfs"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
refers_to: ["fund-admin-recovery-plan"]
related: ["fund-admin-runbook", "galleon-system-overview", "ballast-system-overview", "anchor-system-overview"]
---

# Navigator Fund Services System Overview

## Purpose

Navigator Fund Services is the mutual fund and ETF unitholder recordkeeping platform with the NAV calculation interface and distribution processing. It is a **resilience tier 2** system: important, with a longer tolerance for outage than tier 1.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Wealth Management | Business owner; accepts risk for the platform |
| Head of Fund Operations | Product and process rules for the business line |
| Head of Operations Centres | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Fund operations staff.
- Dealer service teams.
- Fund accounting.
- Compliance and regulatory reporting teams.

## Architecture and hosting

Navigator Fund Services is a vendor package hosted by the vendor. It maintains unitholder records, processes dealer orders, receives NAV from fund accounting and produces distributions and statements.

Navigator Fund Services is a vendor package hosted and operated by the vendor in Canada. Juniper Bay owns the connections, configuration and the relationship. It sits in the **Asset management** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Galleon | In | Positions and trades for fund accounting |
| Ballast | Both | Unitholder orders from brokerage accounts |
| Anchor | Out | Daily accounting postings |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

Navigator holds unitholder records and transactions. It is classified **Confidential – Client**.

## Support and change

Operations Centres run the service; Application Engineering supports interfaces. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Navigator Fund Services Operations Runbook*.

## Resilience

Navigator Fund Services's recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Navigator Fund Services Disaster Recovery and Resilience Plan*. Plans are held and exercised under the *Business Continuity and Disaster Recovery Standard*, and the platform is in scope of the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.
