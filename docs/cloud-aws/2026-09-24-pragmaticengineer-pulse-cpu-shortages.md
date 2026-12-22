---
title: "The Pulse: a new trend of CPU shortages"
source: "The Pragmatic Engineer"
date: 2026-09-24
topic: cloud-aws
tags: [cloud, capacity-planning, cpu, spot-instances, ai-agents]
link: "https://newsletter.pragmaticengineer.com/p/the-pulse-a-new-trend-of-cpu-shortages"
gmail_thread: "1a0d45470aa3038f"
---

## Summary

A free bonus section from The Pulse: after GPU and memory shortages, cloud CPUs are now scarce. Spot discounts have largely disappeared, reservations need months of lead time and are sometimes refused, and even large companies cannot buy more. The causes are reinforcement learning and agent workloads running lots of CPU-bound tools, plus fab and DRAM capacity being diverted to GPUs and HBM.

## Key takeaways

- Start capacity-planning CPUs: server orders reportedly take about six months instead of 1-2 weeks, prices are up 10-20%, and planning up to 12 months ahead may be needed.
- If you relied on spot instances for dynamic workloads, consider committing to fixed capacity now, even at a higher price.
- Use what you have more efficiently: find CPU-heavy services that need not be, and consolidate low-utilization services onto fewer nodes.
- Agent workloads (compiling, testing, linting in cloud sandboxes) are CPU-heavy; AI data-centre CPU:GPU ratios have moved from about 1:8 to 1:4 and may reach 1:1.
- Supply is squeezed because TSMC lines favour GPUs and memory makers favour HBM over DRAM.

## Links

- [The Pulse: a new trend of CPU shortages](https://newsletter.pragmaticengineer.com/p/the-pulse-a-new-trend-of-cpu-shortages) — The issue (not read: from issue text).
- Katelyn Lesse on CPU capacity planning, and earlier pieces on Ramp's Inspect agent and memory price spikes — Only redirect links in the email (not read: from issue text).

## Packages and tools

- [turbopuffer](https://turbopuffer.com) — CPU-based search/vector database whose CEO describes the shortage · area: databases-orms

## Worth learning next

- Review reserved instances and savings plans on AWS and how to forecast compute demand.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-pulse-a-new-trend-of-cpu-shortages
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d45470aa3038f)
