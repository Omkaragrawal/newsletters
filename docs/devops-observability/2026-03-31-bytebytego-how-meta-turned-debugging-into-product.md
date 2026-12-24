---
title: "How Meta Turned Debugging Into a Product"
source: "ByteByteGo"
date: 2026-03-31
topic: devops-observability
tags: [incident-response, root-cause-analysis, on-call, observability, case-study]
link: "https://blog.bytebytego.com/p/how-meta-turned-debugging-into-a"
gmail_thread: "19d4489223fa80aa"
---

## Summary

A walkthrough of DrP, Meta's platform for turning incident investigation know-how into code. Instead of runbooks and personal scripts, engineers write "analyzers" with DrP's SDK: tested, code-reviewed, CI/CD-deployed investigation workflows that pull data, look for anomalies and follow decision trees, returning structured findings. Analyzers trigger on alerts, chain into other services' analyzers across dependency boundaries, annotate the page with a diagnosis and can open a revert task. DrP runs across 300 teams with over 2,000 analyzers and 50,000 automated analyses a day, and cut mean time to resolve by 20-80%.

## Key takeaways

- Treat investigation as software: an analyzer goes through code review, is backtested against past incidents before deploy, and is updated through the normal pipeline when the system changes, so it doesn't rot like a runbook.
- The leverage comes from composition: in microservices the root cause is rarely where symptoms appear, so an API analyzer hands its gathered context to the downstream storage analyzer and gets back a confirmed cause, with no Slack ping-pong.
- Shared SDK building blocks do most of the work: anomaly detection, time-series correlation against deploys and config changes, and dimension analysis that slices metrics by region, device or data center to localise a problem.
- Incident response has three layers, coordination (Netflix's Dispatch), investigation (DrP) and remediation; Meta invested deepest in investigation and keeps humans approving fixes rather than auto-remediating.
- Maturity ladder to place your team on: tribal knowledge, wiki runbooks, ad-hoc scripts, testable analyzers, composable platform; most teams sit at step two or three.
- The cost is real: analyzers are code to maintain, trading unpredictable on-call toil for planned engineering work.

## Links

- [DrP: Meta's Root Cause Analysis Platform at Scale](https://engineering.fb.com/2025/12/19/data-infrastructure/drp-metas-root-cause-analysis-platform-at-scale/) — Meta's engineering blog post introducing DrP, its analyzers and its results. (not read: fetch limit)
- [DrP: Meta's Efficient Investigations Platform at Scale](https://arxiv.org/abs/2512.04250) — The paper describing DrP's SDK, backtesting, chaining across services and the Insights feedback loop. (not read: fetch limit)
- [Netflix Dispatch](https://github.com/Netflix/dispatch) — Netflix's open-sourced incident coordination tool that pulls the right people and resources together during an incident (the repo has since been marked for archiving). (not read: fetch limit)
- [Netflix open-sources Dispatch (InfoQ)](https://www.infoq.com/news/2020/03/netflix-open-source-dispatch/) — Coverage of Netflix's incident management approach and the Dispatch release. (not read: fetch limit)

## Packages and tools

- [Dispatch](https://github.com/Netflix/dispatch) — Netflix's open-source incident management and coordination tool. · area: observability

## Worth learning next

- Writing automated triage for your own alerts (for example a Lambda or worker that correlates an alarm with recent deploys and config changes).
- Dimension analysis and time-series correlation basics for CloudWatch or Prometheus metrics.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-meta-turned-debugging-into-a
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d4489223fa80aa)
