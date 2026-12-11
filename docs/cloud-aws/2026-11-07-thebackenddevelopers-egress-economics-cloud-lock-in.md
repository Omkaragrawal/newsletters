---
title: "Egress Economics: Why Cloud Exit Fees Are the New Vendor Lock-In"
source: "The Backend Developers"
date: 2026-11-07
topic: cloud-aws
tags: [aws, cost-optimization, finops, vendor-lock-in]
link: "https://thebackenddevelopers.substack.com/p/egress-economics-why-cloud-exit-fees"
---

## Summary
Cloud egress fees are being forced toward zero by the EU Data Act (cost-based by 2025, zero by January 2027), and several providers launched zero-egress programs ahead of the deadline. The post argues the lock-in has not gone away; it has moved from billing to architecture, because data gravity and managed-service dependencies make migration expensive in engineering time. It cites estimates that an unplanned cloud-to-cloud move costs 1.5 to 3 times the annual contract, then lists practical levers to cut transfer costs today and to design for "transactional exit".

## Key takeaways
- Published per-GB egress prices hide extra charges: cross-AZ transfer, NAT gateway processing, API surcharges, and lost volume discounts for bursty traffic.
- With exit fees disappearing, the real switching cost is labour: rewriting against proprietary APIs, running two environments in parallel and retraining the team.
- Biggest savings levers: private interconnects (can cut transfer costs by more than half), keeping chatty workloads in one AZ, compressing and deduplicating before transfer, and serving from a CDN edge.
- A boto3 Cost Explorer script grouped by service is a quick way to find which services drive data-transfer spend.
- OpenCost (Kubernetes-native) and Grafana's cloudcost-exporter give per-workload and near-real-time cost attribution instead of surprise monthly bills.
- Treat exit readiness as ongoing: open standards, portable APIs, data export clauses in contracts, and periodic exit drills.

## Worth learning next
- Map your AWS data-transfer line items (cross-AZ, NAT gateway, inter-region) and how VPC endpoints avoid NAT charges.
- Try OpenCost on a Kubernetes cluster to attribute network and compute cost per namespace or deployment.
