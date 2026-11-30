---
title: "Electronic FX Price Stream Halt and Restart Procedure"
id: capital-markets-global-markets-foreign-exchange-procedure
division: capital-markets
classification: internal
doc_type: procedure
owner: "Head of Global Markets – Foreign Exchange"
version: "1.0"
effective: 2026-03-30
review: 2027-03-30
summary: "Steps for halting and restarting client price streams in Flux when market data, risk or technical conditions require it."
systems: [flux-fx, market-data-hub, crestline]
products: [fx-services]
policies: [incident-mgmt-standard, change-mgmt-standard]
related: [capital-markets-global-markets-foreign-exchange-overview, fx-services-operating-guide, flux-fx-recovery-plan, electronic-fx-expansion-charter]
---

# Electronic FX Price Stream Halt and Restart Procedure

## Purpose and scope

This procedure sets out when and how the FX desk halts or restarts electronic price streams in Flux. It protects the bank and clients from stale or erroneous prices. It applies to the electronic FX team, FX traders, the Middle Office and Application Engineering support.

## Triggers for a halt

- The market data feed from Ticker is stale or shows implausible values.
- A pricing or credit service that Flux depends on, including Crestline limit checks, is unavailable.
- Quote rejection or latency alerts exceed thresholds agreed in the Flux runbook.
- A currency event (a central bank announcement, a peg break, a market closure) makes prices unreliable.
- The desk's position or limit utilization requires action under the *Trading Book Limits and Delegation Policy*.

## Roles

The **electronic FX trader on duty** may halt any stream immediately. The **Head of Global Markets – Foreign Exchange** or delegate authorizes restarts. **Application Engineering on-call** investigates technical causes. The **Middle Office** reconciles trades done during the event.

## Procedure

1. **Halt.** The trader uses the Flux control panel to halt the affected pairs or the whole stream. Flux stops quoting and rejects incoming orders at the last valid price status.
2. **Announce.** The trader posts to the FX desk chat and notifies sales so they can contact clients. If clients may be affected for more than a short period, a client notice is sent through the portal.
3. **Log.** The trader records the reason, time and pairs in the Flux event log, and opens an incident if a technical fault is suspected, following the *Technology and Cyber Incident Management Standard*.
4. **Diagnose.** Application Engineering and the desk confirm the cause and the data state; Ticker support confirms feed health.
5. **Test.** Before restart, the trader checks prices against independent sources and runs a test quote on internal clients.
6. **Restart.** The authorizing head approves the restart, normally staged: internal clients, then electronic clients, then streaming APIs.
7. **Reconcile.** The Middle Office reviews all trades and rejections during the event for fair treatment and settles any client claims according to the best-execution policy.

## Controls and records

Every halt and restart has a named approver. The log is reviewed weekly and summarized for the Capital Markets Risk Committee. Records follow the retention policy.
