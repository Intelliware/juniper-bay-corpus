---
title: "Infrastructure Capacity Planning"
id: capacity-planning
division: technology
classification: internal
doc_type: calculation-methodology
owner: "Head of Infrastructure and Cloud"
version: "2.3"
effective: 2026-05-15
review: 2027-05-15
summary: "How Infrastructure and Cloud forecasts peak demand on the mainframe, private cloud and public cloud, applies trend and seasonal uplifts and compares the result with headroom thresholds."
systems: [mainframe, private-cloud, cloud-platform]
refers_to: [capacity-planning-parameters]
related: [sop-capacity-review, mainframe-system-overview, private-cloud-system-overview, cloud-platform-system-overview, technology-infrastructure-and-cloud-procedure]
---

# Infrastructure Capacity Planning

## Purpose and scope

This methodology explains how Infrastructure and Cloud decides when the platforms need more capacity. It covers Bedrock (the mainframe), Drydock (the private cloud) and Skyward (the public-cloud landing zone). It turns usage history into a forecast of peak demand, applies uplifts for known peak events such as payday, tax season and fiscal year end, and compares the forecast with usable capacity. Platform owners present the result in the quarterly capacity review, and Finance uses it for purchase and commitment planning.

## Formula

Step 1. Peak-to-average ratio, a measure of how spiky demand is:

```text
Peak-to-average ratio = Peak demand ÷ Average demand over the same period
```

Step 2. Linear trend. Fit a line to the last n monthly peaks by least squares:

```text
Trend slope b = Σ (t − mean t)(peak − mean peak) ÷ Σ (t − mean t)²
Trend intercept a = mean peak − b × mean t
Baseline peak at month t = a + b × t
```

Step 3. Forecast peak, with the seasonal and event uplift for the month in which the event falls:

```text
Forecast peak(t) = Baseline peak(t) × Event uplift(t) + Planned workload additions(t)
```

Where growth is stated as an annual percentage rather than fitted, as it is for the mainframe, baseline peak at month t is the current peak × (1 + growth rate)^(t ÷ 12).

Step 4. Headroom and time to threshold:

```text
Headroom(t) = (Usable capacity − Forecast peak(t)) ÷ Usable capacity
Months to threshold = (Usable capacity × (1 − Headroom threshold) − Baseline peak now) ÷ Trend slope
Order date = Date of breach − Procurement lead time
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Peak demand | Highest four-hour rolling average on the mainframe; 95th percentile of five-minute readings on private and public cloud | MIPS, vCPU | Platform monitoring in Bedrock, Drydock and Skyward |
| Usable capacity | Installed capacity less the capacity held back for failover and maintenance | MIPS, vCPU | Platform inventory |
| Event uplift | Multiplier for a known peak event, above the normal peak | ratio | Parameter schedule |
| Planned workload additions | Demand from approved projects and migrations, from the portfolio plan | MIPS, vCPU | Cloud migration plans, project intake |
| Headroom threshold | Minimum headroom accepted for the platform | percent | Parameter schedule |
| Procurement lead time | Time to order, deliver and install capacity | months | Infrastructure and Cloud sourcing |

## Conventions

- Demand is measured at the platform level and in the unit the platform is bought in. Mainframe demand is in MIPS and cloud demand is in vCPU and in storage terabytes; memory and storage are planned the same way.
- At least 24 months of history are used where available, and the fit is reviewed visually for step changes from migrations. A step change is handled as a planned workload addition, not as trend.
- Payday, tax season and year-end peaks are applied only to the months in which they fall. The forecast is the highest month in the planning horizon.
- Failover capacity is not usable capacity. For tier 1 workloads, usable capacity is what remains with one data centre or one zone lost.
- Public-cloud capacity is elastic but constrained by quotas and commitments; the plan checks both the quota limit and the committed capacity.
- The result is rounded to the nearest 10 MIPS or vCPU. Headroom is shown to one decimal.
- Where history is shorter than a year, the plan uses the lower of the fitted trend and the growth rate approved by the platform owner, and notes the limitation.

## Worked example

Illustrative values, not current parameters.

1. A mainframe has usable capacity of 10,000 MIPS and a current peak of 7,200 MIPS. Planned growth is 5 percent a year, and the illustrative tax-season uplift is 1.10. Forecast peak a year ahead = 7,200 × 1.05 × 1.10 = 8,316 MIPS. Headroom = (10,000 − 8,316) ÷ 10,000 = 16.8 percent.
2. A private cloud cluster has usable capacity of 4,000 vCPU. Its last six monthly peaks are 2,320, 2,355, 2,392, 2,433, 2,471 and 2,508 vCPU. The least-squares slope is 37.97 vCPU a month and the intercept is 2,280.27, so the fitted peak in month 6 is 2,508.10.
3. With an illustrative threshold of 30 percent headroom, the peak limit is 4,000 × 0.70 = 2,800 vCPU. Months to threshold = (2,800 − 2,508.10) ÷ 37.97 = 7.69 months, so the threshold is crossed in the eighth month after the last reading.
4. With an illustrative lead time of four months, capacity must be ordered about three to four months from now.

## Parameters

The calibrated parameters are the headroom thresholds for each platform, the uplifts for payday, tax season and year end, and the planning horizon. Current values are in the *Infrastructure Capacity Planning: Parameter Schedule*.

## Controls and governance

- The Head of Infrastructure and Cloud owns the method; platform owners approve their own forecasts.
- Forecasts are compared with actuals each quarter and the error is reported. An error above the planning tolerance triggers a refit.
- The quarterly capacity review follows the *Capacity Review* procedure and is chaired by the Head of Infrastructure and Cloud.
- Breaches of the red threshold are reported to the Technology and Cyber Risk Committee, with the funded plan to remove them.

## Regulatory basis

OSFI Guideline B-13 on technology and cyber risk expects the bank to monitor and plan capacity so that technology can support its operations. OSFI Guideline E-21 on operational resilience expects critical operations to have the capacity to stay within their impact tolerances.

## Related documents

*Capacity Review* procedure; *Bedrock System Overview*; *Drydock System Overview*; *Skyward System Overview*; *Public Cloud Account Provisioning Procedure*.
