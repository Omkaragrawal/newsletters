---
title: "How I Cut Observability Costs by 60% in 2 Days"
source: "Engineering Leadership (Gregor Ojstersek)"
date: 2026-08-10
topic: devops-observability
tags: [observability, logging, cost-optimization, metrics, cardinality]
link: "https://newsletter.eng-leadership.com/p/how-i-cut-observability-costs-by"
gmail_thread: "19fec3c512a8ed4c"
---

## Summary

Guest author John Gallagher, a principal engineer, explains how he noticed an observability bill that had crept from about $1,000 to $2,500 a month in six months while traffic fell, and cut it by 60% with two days of work spread over two to three weeks. He walks through six steps (learn the pricing model, pick one signal, group by message pattern, check usage, remove noise one change at a time, keep monitoring), three real examples of waste, and a checklist for engineering managers.

## Key takeaways

- Learn the vendor's pricing model before optimizing: on per-event pricing cut the number of log lines (a 1 KB and a 10 KB log cost the same); on per-volume pricing shrink log size instead.
- Group logs by message pattern (variables like user IDs and IPs templated out) and sort by volume; in the top 50 patterns about 40% were valuable, 50% unknown and 10% waste, and the waste was 10 to 15 small patterns adding up to $1,500 a month, not one big offender.
- Before deleting a log, check dashboards, alert rules, and the queries engineers actually ran during incidents and postmortems; if unsure, keep it.
- Remove noise in order: your own code, then library config (or a logger-level filter for an exact message), then forgotten third-party vendor log integrations; blocking at ingest is the last resort, and confirm blocked data isn't still billed.
- Ship each removal as its own small PR and watch that pattern's volume drop to zero after deploy (deploy events in the logs make this easy to see).
- High-cardinality metric tags scale cost linearly per time series: tagging a p95 latency metric by controller and action (200+ combinations) was on track to cost $800 in three weeks; deriving it from logs on demand was enough.
- Costs should track team size, traffic, system complexity and tool usage; graph monthly cost and alert on a 20%+ month-over-month jump, and give one owner a day a month for the review.

## Packages and tools

- [Ruby on Rails](https://github.com/rails/rails) — Web framework of the app whose per-controller/action metric tags caused the cardinality blow-up. · area: web-frameworks

## Worth learning next

- Log pattern grouping and sampling in your own stack (for example pino or OpenTelemetry log processors in Node.js) and how your vendor bills logs, metrics and traces.
- Metric cardinality budgets and head vs tail trace sampling.

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/how-i-cut-observability-costs-by
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fec3c512a8ed4c)
