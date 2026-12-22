---
title: "SRE in 90 Minutes: 15 Concepts Every Backend Engineer Should Know"
source: "System Design Nuggets"
date: 2026-10-06
topic: devops-observability
tags: [sre, slo, sli, sla, golden-signals, reliability]
link: "https://designgurus.substack.com/p/15-sre-concepts-every-engineer-should"
gmail_thread: "1a11145c3564c454"
---

## Summary

A guide to 15 site reliability engineering concepts, from SLIs, SLOs and SLAs through error budgets, observability, incident management, chaos engineering and graceful degradation, each with its mechanism, trade-off and an interview phrasing. The email covers why SRE exists and the first three concepts (SLIs, SLOs, SLAs); the remaining twelve are in the web version.

## Key takeaways

- SRE came from Google's incentive mismatch between developers rewarded for shipping and operations rewarded for stability; the same team now owns reliability, and reliability is treated as a feature with an explicit cost.
- An SLI measures what users feel: request success rate and p99 latency are SLIs, CPU utilisation is just a metric. Use the four golden signals: latency, traffic, errors, saturation.
- Report latency as percentiles and separate success from error latency, since fast failures drag the average down. Count implicit errors too (a 200 with wrong data, or a response so slow the user gave up).
- Saturation (memory, thread or connection pool exhaustion) is predictive: it warns before errors or latency show up.
- Pick SLIs by system type: success rate and p99 for APIs, throughput and correctness for batch pipelines, durability and availability for storage.
- Set SLOs from user need, not what sounds impressive: if p99 is 120 ms today and users complain above 500 ms, a 300 ms SLO leaves buffer. Tier them (payments 99.99% is about 52 min/year, core API 99.9% about 8.7 h, analytics 99.5%, internal tools 99%).
- Make the external SLA looser than the internal SLO (for example 99.5% vs 99.9%) so the team can catch degradation before contractual credits kick in.

## Worth learning next

- Error budgets and burn-rate alerting on top of SLOs
- Measuring p99 latency and success rate at the load balancer for a Node.js API

## Source

- Issue on the web: https://designgurus.substack.com/p/15-sre-concepts-every-engineer-should
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a11145c3564c454)
