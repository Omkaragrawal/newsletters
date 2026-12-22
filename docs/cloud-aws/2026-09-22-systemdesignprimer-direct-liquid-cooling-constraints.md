---
title: "Direct Liquid Cooling (DLC) Constraints"
source: "System Design Primer"
date: 2026-09-22
topic: cloud-aws
tags: [data-centers, hardware, storage, capacity-planning]
link: "https://systemdesignprimer.substack.com/p/direct-liquid-cooling-dlc-constraints"
gmail_thread: "1a0c8400e7794efc"
---

## Summary

A short teaser on why data centers move to direct liquid cooling: a high-density storage rack can draw about 45 kW while air cooling tops out around 20-25 kW per rack. It explains the cold-plate and two-loop design joined by a coolant distribution unit (CDU) and warns that liquid cooling usually covers only CPUs and GPUs. The full deep dive (CDU sizing, N+1 pumps, leak detection) is promised for a later week.

## Key takeaways

- Heat limits throughput, not just hardware life: one NVMe array lost close to half its sustained throughput once rack ambient passed 35°C, which surfaced only as a doubled nightly backup window.
- DLC bolts a cold plate onto the CPU or GPU and pumps fluid through a technology loop; a CDU exchanges heat (not fluid) with the facility loop.
- NVMe drives, DIMMs and NICs still rely on airflow, so a "liquid-cooled" rack can still throttle storage if fans are cut.
- Know each rack's cooling capacity in kW and check it against the storage density roadmap.

## Links

- [Direct Liquid Cooling (DLC) Constraints](https://systemdesignprimer.substack.com/p/direct-liquid-cooling-dlc-constraints) — The post itself with the two-loop flow diagram (not read: from issue text).

## Worth learning next

- Thermal and power limits as an input to capacity planning for self-hosted GPU or storage nodes.

## Source

- Issue on the web: https://systemdesignprimer.substack.com/p/direct-liquid-cooling-dlc-constraints
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0c8400e7794efc)
