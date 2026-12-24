---
title: "Software engineering at a proprietary trading company: Optiver"
source: "The Pragmatic Engineer"
date: 2026-08-11
topic: engineering-career
tags: [engineering-culture, platform-engineering, low-latency, ownership, postgres, case-study]
link: "https://newsletter.pragmaticengineer.com/p/optiver"
gmail_thread: "19ff1a5040aede37"
---

## Summary

A Pragmatic Engineer deep dive into how engineering works at Optiver, an Amsterdam-based proprietary trading firm (about 2,200 staff, 950 engineers, 10M+ trades a day on 100 exchanges). It explains the trading landscape (buy/sell side, prop shops vs hedge funds, four eras of trading), how engineers, researchers and traders work together under a "build and own" culture, the move from regional systems to a global platform, and the three-layer tech stack with its Postgres, Kafka and CI customisations. The free part ends at the hardware section; FPGAs, networks, engineering practices, AI use and hiring are behind the paywall.

## Key takeaways

- Latency is now the floor, not the moat: Optiver spends more on better models than on shaving latency, pairing slow models that set signals with fast edge models that trade in real time.
- Every trading app is the same loop (signals, strategy, execution) wrapped in a risk system that can block trades or stop strategies; execution is kept logic-free as a hard separation of concerns.
- 30-40% of Optiver's engineers work on platform, versus a more typical 15-20%, after a "unblock yourself" regional era left duplicated services and fragmented stacks; the platform now adds an AI gateway and an MCP hosting platform for agents.
- Standard tools, heavily tuned: CI on bare-metal GitHub Actions runners with a custom webhook-based observability layer (Actions lacks queue-time and utilisation metrics), a nanosecond Postgres timestamp type, and "PG Feed", a WAL-based fan-out channel used instead of Kafka where extra disk I/O would add latency.
- AI coding tools raised build counts per engineer, which matters when CI runs on fixed bare-metal capacity that must be planned like production.
- Cautionary tale that shapes the culture: Knight Capital lost $440M in 2012 from one bad deploy, so speed is paired with strong risk controls.
- Ownership from day one: engineers design, build, test, deploy and monitor (no QA hand-off), bring multiple options with trade-offs to design reviews, and new hires ship production changes early.

## Links

- [Optiver](https://www.optiver.com/) — The firm's site, describing itself as a technology- and research-driven trading firm combining researchers, developers and traders.
- [Knight Capital Group: 2012 stock trading disruption](https://en.wikipedia.org/wiki/Knight_Capital_Group#2012_stock_trading_disruption) — One server missed a deploy, a repurposed flag revived old "Power Peg" code, orders fired endlessly across 148 stocks, causing a $440M loss and a rescue then merger.
- [Optiver reports robust financial results for 2025](https://www.optiver.com/insights/news/optiver-reports-robust-financial-results-for-2025/) — 2025 net profit of about €1.77B (up 29%) on net trading income of about €4.56B (up 30%), in its 40th year.
- [Option (finance)](https://en.wikipedia.org/wiki/Option_(finance)) — Definition of an option: the right, not the obligation, to buy or sell an asset at a strike price by a date, for a premium.
- [Black–Scholes model](https://en.wikipedia.org/wiki/Black%E2%80%93Scholes_model) — The classic option-pricing model based on continuous hedging, still widely used despite assumptions like constant volatility.
- [Hudson River Trading on NVIDIA Blackwell (NVIDIA resources)](https://resources.nvidia.com/en-us-financial-services-industry/hudson-river) — Cited as HRT discussing Blackwell GPU deployments at NVIDIA GTC; the link now redirects to NVIDIA's home page. (not read: failed)
- [Jump Trading Signals](https://www.jumptrading.com/signals) — Jump's news page, headlining that it is among the first financial firms to adopt NVIDIA's Vera Rubin platform for its deep-learning research data centres.
- [MCP Protocol: a new AI dev tools building block](https://newsletter.pragmaticengineer.com/p/mcp) — Earlier Pragmatic Engineer piece on how the Model Context Protocol lets AI IDEs connect to databases and other tools, with security caveats.
- [The Platform and Program Split at Uber](https://newsletter.pragmaticengineer.com/p/program-platform-split-uber) — How Uber split engineering into long-lived program teams (business goals) and platform teams (shared foundations), and the challenges platform teams face.
- [Memoization](https://en.wikipedia.org/wiki/Memoization) — Caching results of pure function calls so repeated inputs return stored answers; Optiver burns precomputed responses into chips for the ultra-low-latency loop.
- [Optiver on GitHub](https://github.com/optiver) — The firm's GitHub org with about 14 repos, mostly forks and tools; timestamp9 is the best known.
- [VHDL](https://en.wikipedia.org/wiki/VHDL) — IEEE 1076 hardware description language used to model and verify digital systems, used here for FPGA work.
- [SystemVerilog](https://en.wikipedia.org/wiki/SystemVerilog) — IEEE 1800 hardware description and verification language extending Verilog, also used for FPGA development.

## Packages and tools

- [optiver-asyncpg](https://github.com/optiver/optiver-asyncpg) — Optiver's fork of asyncpg, the performance-focused async PostgreSQL client for Python. (not read: fetch limit) · area: databases-orms
- [vulcan-py](https://github.com/optiver/vulcan-py) — Python build tool that makes lockfiles from pyproject.toml to pin transitive dependencies, building wheels, sdists and shiv binaries on setuptools. · area: build-tooling
- [opti-napalm](https://github.com/optiver/opti-napalm) — Optiver's fork of NAPALM, a library for automating and simulating network equipment. (not read: fetch limit) · area: devops-infra
- [timestamp9](https://github.com/optiver/timestamp9) — PostgreSQL extension adding a nanosecond-precision timestamp type stored as 64-bit nanoseconds since the epoch, with casts, comparison and indexing. · area: databases-orms
- [GitHub Actions](https://github.com/features/actions) — CI platform Optiver runs on bare-metal runners with a custom observability layer built on webhooks. · area: devops-infra
- [Kafka](https://kafka.apache.org/) — Event streaming platform used widely at Optiver alongside Postgres. · area: messaging-queues
- [Databricks](https://www.databricks.com/) — Data platform Optiver built its whole data layer around. · area: devops-infra

## Worth learning next

- Postgres logical decoding and the WAL as a low-latency change feed, versus LISTEN/NOTIFY and Kafka for fan-out.
- CI capacity planning and queue-time metrics for self-hosted GitHub Actions runners.
- Platform vs program team splits and how to measure a platform team's impact.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/optiver
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ff1a5040aede37)
