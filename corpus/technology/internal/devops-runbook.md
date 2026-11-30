---
title: "Shipwright Operations Runbook"
id: devops-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Application Engineering"
version: "3.0"
effective: 2026-08-04
review: 2027-08-04
summary: "How to run Shipwright: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [devops, cloud-platform, private-cloud, service-desk]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [devops-recovery-plan]
related: [devops-system-overview, devops-recovery-plan, cloud-platform-system-overview, private-cloud-system-overview, service-desk-system-overview]
---

# Shipwright Operations Runbook

## Purpose and scope

Shipwright is the software delivery platform. This runbook covers the repositories, build runners, the artifact registry, security scanning and the deployment stages.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Shipwright Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Shipwright System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the repository service and the pipeline controller are healthy.
2. Check build queue wait times against the target.
3. Review the scanning results for new critical findings blocking releases.
4. Confirm that the artifact registry replication to the second region is current.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| Continuous | Builds and pipeline runs |
| 01:00 | Repository backup |
| 02:00 | Artifact registry garbage collection |
| 03:00 | Dependency vulnerability database update |
| Tuesday and Wednesday 22:00 | Standard deployment window |
| Monthly | Runner image rebuild |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Build queue wait | Median wait above 10 minutes | Scale the runner pool; check for a runaway pipeline |
| Registry replication lag | Second region more than 15 minutes behind | Check replication and storage |
| Scan database stale | Vulnerability data older than 48 hours | Check the feed and escalate to Cyber Security |
| Secret detected | A commit contains a credential | Block the commit, rotate the secret and notify the owner and Cyber Security |

## Common incidents

### Builds queueing during a release peak

**Symptom:** Teams wait hours for builds

**Response:** Scale runners and pause low-priority scheduled pipelines through the pipeline controller.

### Deployment fails to Drydock

**Symptom:** Pipeline stage can't reach the target

**Response:** Check the connection between Skyward and Drydock via the Tideline Network and retry; do not bypass approval.

### A pipeline change breaks many pipelines

**Symptom:** Shared templates fail

**Response:** Revert the template version in the repository and notify engineering teams.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Shipwright on-call.
2. **Shipwright application support.** First technical response. Works the runbook steps and brings in the owning engineering team where a pipeline is at fault.
3. **Third line.** The in-house development team with the Head of Application Engineering as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Platform changes on Wednesday between 18:00 and 20:00 Eastern, and never in a freeze window set by the release calendar. Template changes are rolled out gradually. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *Shipwright System Overview* needs the owner of the connected system as an approver.
