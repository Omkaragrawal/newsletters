---
title: "A Crash Course on High Availability"
source: "System Design One"
date: 2026-02-28
topic: system-design
tags: [availability, sla, slo, sli, reliability, disaster-recovery]
link: "https://newsletter.systemdesign.one/p/what-is-high-availability"
gmail_thread: "19ca453b6606c749"
---

## Summary

Issue #126 of Neo Kim's newsletter introduces high availability: keeping a service usable while parts of it fail, like carrying a spare tyre. The free part covers the fundamentals: SLA, SLO and SLI, "nines" of availability, the recovery metrics (RTO, RPO, MTTD, MTTR, MTBF, MTTF) and the availability formula. The rest of the post (HA patterns and techniques) is for paid subscribers only, so this note covers the fundamentals section. The issue's two reference links (SLA/SLO/SLI and recovery metrics explainers) were tracking redirects that could not be resolved.

## Key takeaways

- Availability = MTBF / (MTBF + MTTR): a system that runs 1,000 hours between failures and takes 1 hour to fix is at 99.9%. You raise availability by failing less often or, usually cheaper, by recovering faster.
- Each extra nine cuts downtime sharply: 99% allows over 3 days of outage a year, 99.9% about 8 hours. Past three nines, every nine costs more redundancy, automation and testing for less gain.
- SLA is the external promise with penalties, SLO the stricter internal target that leaves a margin (for example SLA 95%, SLO 98%), SLI the measured metric such as the share of failed requests.
- RTO is how long you may be down; RPO is how much data you may lose (an RPO of 5 minutes means up to 5 minutes of writes are gone). They drive backup and replication choices.
- MTTD (time to notice) is part of every outage, so monitoring and alerting directly buy availability; MTTF applies to parts that are replaced, not repaired.

## Packages and tools

- [Eraser](https://www.eraser.io/) — Diagramming tool used for the issue's block diagrams. · area: utilities

## Worth learning next

- Defining SLOs and error budgets for a Node.js API, and alerting on burn rate.
- Choosing RTO/RPO for a payments or webhook service and the replication setup each needs (async replicas, multi-AZ, point-in-time recovery).
- HA patterns the paid section covers: redundancy, failover, health checks, load balancing across zones.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/what-is-high-availability
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ca453b6606c749)
