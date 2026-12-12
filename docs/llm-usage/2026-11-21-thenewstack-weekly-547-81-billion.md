---
title: "$81 billion"
source: "The New Stack"
date: 2026-11-21
topic: llm-usage
tags: [coding-agents, llm-cost, agent-harness, kubernetes]
link: ""
gmail_thread: "1a1fe6da17926553"
---

## Summary

The New Stack's weekly update (issue 547), framed around the value and cost of AI. The editor's note compares what different models cost to reach the same result on coding and incident-investigation tests, and the essential reads cover how much an agent harness shapes benchmark scores, long-running autonomous coding agents, AI-found Linux security flaws, Postgres/ClickHouse integration and automated Kubernetes right-sizing.

## Key takeaways

- Cost per result matters: in one comparison, two frontier models produced the same scores over nine runs, but one cost about 4x more ($8.98 vs $2.29) and took twice as long.
- Cheaper specialised coding models can reach most of a frontier model's performance at a fraction of the price, but may not suit long-running agent work.
- The harness changes the score: one model went from 12.8% standalone to 39% inside an agent harness on the same benchmark.
- "Harness engineering" means giving coding agents tests, feedback loops and guardrails so they catch their own mistakes before human review; model review is for what tests cannot answer (right approach, missed cases).
- Kubernetes right-sizing driven by eBPF telemetry can be automated within bounds that engineers set.

## Links

- [Claude Fable 5.2 vs. Opus 5.5: Same scores at almost 4x the cost](https://thenewstack.io/claude-fable-5-2-vs-opus-5-5/) — Hands-on tests (a scheduling task, a bug fix in an invoicing repo and an incident investigation) found both models scored the same, but Opus 5.5 finished faster at about a quarter of the cost. The author recommends Opus for most work and Fable only for harder problems.
- [Microsoft's new coding model promises near-Opus performance at 5% of the cost](https://thenewstack.io/microsoft-mai-code-2/) — At Ignite, Microsoft launched MAI Code 2 and Code 2 Flash, claiming 96 to 98% of the performance of Claude Opus 5.5 and GPT-6.1 Sol at 5 to 40% of the cost. They target everyday coding rather than frontier tasks and are available in GitHub Copilot, with Flash in limited preview on Microsoft Foundry.
- [Dax Raad rebuilt his browser tool in Rust for $60. Then memory use fell 97%.](https://thenewstack.io/opencode-browse-rust-rewrite/) — OpenCode developer Dax Raad had an agent rewrite the Browse automation tool from Node to Rust for about $60. The binary shrank to 4.3 MB and per-connector memory dropped from about 190 MB to 5.6 MB, but he now has to maintain the generated code himself.
- [Google's Gemini 4 Neon tripled its coding score without changing the model](https://thenewstack.io/gemini-neon-antigravity-harness/) — Gemini 4 Neon scored 12.8% on SWE-sweep in a minimal harness but 39% inside Antigravity. The comparison shows how much the agent harness, not just the model, drives benchmark results.
- [An engineer didn't message his AI for 22 of 44 days. It built an Android app anyway.](https://thenewstack.io/cognition-devin-bots-management/) — Cognition's Devin Bots put an AI agent in charge of a team of Devin coding agents. Over 44 days one bot merged more than 1,000 pull requests and wrote about 345,000 lines for an Android app, though questions about verification and dependency conflicts remain.
- [OpenAI spent $1.2 million finding nearly 1,000 Linux security flaws. Sam Altman says this is just the beginning.](https://thenewstack.io/openai-entire-ai-stack/) — OpenAI spent about $1.2M finding and exploiting close to 1,000 Linux kernel vulnerabilities. Altman uses it to argue that OpenAI owns the full stack, from its in-development Jalapeño inference chip to agents, and that compute is the main constraint.
- [Postgres and ClickHouse can share tables. EnterpriseDB wants one set of rules to govern them.](https://thenewstack.io/edb-altinity-postgres-clickhouse/) — EDB and Altinity are working together so Postgres and ClickHouse can share data through Apache Iceberg under one governance model. The aim is to drop hand-built pipelines between transactional and analytical systems and simplify operations.
- [Groundcover automates Kubernetes sizing. Engineers set the bounds.](https://thenewstack.io/groundcover-autonomous-kubernetes-rightsizing/) — Groundcover's Autonomous Infrastructure beta adjusts CPU and memory requests for Kubernetes workloads using eBPF telemetry from production. Engineers see the recommendations and decide where and how far automation can act.
- [AI agents are getting more complex. Developers shouldn't have to babysit them.](https://thenewstack.io/harness-engineering-coding-agents/) — Podcast with Thoughtworks' Vanitha Kumar on harness engineering: automated tests and feedback loops that let agents correct themselves. It also covers AI factories for standardised agent workloads and rising security concerns going into 2027.
- [Anthropic says Claude writes and reviews 90% of its team's code. The catch is how it checks the work.](https://thenewstack.io/anthropic-claude-code-verification/) — The Claude Code team verifies AI changes with automated checks such as browser automation and differential testing instead of reviewing every diff. Deterministic checks run before model-based review to control cost, and humans stay accountable for each change.

## Packages and tools

- [Claude Opus 5.5 and Fable 5.2](https://www.anthropic.com/claude) — Anthropic's models compared on cost and speed; Opus matched Fable's scores at a quarter of the cost · area: ai-llm
- [MAI Code 2](https://microsoft.ai/news/introducing-mai-code-2-and-mai-code-2-flash/) — Microsoft's new everyday coding models (Code 2 and Code 2 Flash), priced well below frontier models · area: ai-llm
- [GitHub Copilot](https://github.com/features/copilot) — GitHub's coding assistant, where MAI Code 2 is now available · area: ai-llm
- [OpenCode](https://opencode.ai) — Open-source coding agent whose Browse tool was rewritten from Node to Rust · area: ai-llm
- [Rust](https://www.rust-lang.org) — Language used for the Browse rewrite that cut memory use by about 97% · area: runtime
- [Node.js](https://nodejs.org) — Runtime of the original Browse tool · area: runtime
- [QuickJS](https://bellard.org/quickjs/) — Small embeddable JavaScript engine that the Rust Browse binary embeds to run page scripts · area: runtime
- [Chrome DevTools Protocol](https://chromedevtools.github.io/devtools-protocol/) — Protocol the rewritten Browse tool uses to drive the browser · area: testing
- [Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon) — Google model whose coding score tripled when run inside Antigravity · area: ai-llm
- [Antigravity](https://antigravity.google) — Google's agent harness that lifted Neon from 12.8% to 39% on SWE-sweep · area: ai-llm
- [mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent) — Minimal agent harness used as the standalone baseline in the comparison · area: testing
- [Devin](https://devin.ai) — Cognition's coding agent; Devin Bots now manage teams of Devin agents · area: ai-llm
- [PostgreSQL](https://www.postgresql.org) — Transactional database being joined to ClickHouse by EDB and Altinity · area: databases-orms
- [ClickHouse](https://clickhouse.com) — Columnar analytics database in the EDB and Altinity integration · area: databases-orms
- [Altinity](https://altinity.com) — ClickHouse services company partnering with EDB · area: databases-orms
- [EDB](https://www.enterprisedb.com) — EnterpriseDB, the Postgres company leading the shared governance effort · area: databases-orms
- [Apache Iceberg](https://iceberg.apache.org) — Open table format used as the shared layer between Postgres and ClickHouse · area: databases-orms
- [groundcover](https://www.groundcover.com) — eBPF-based observability platform whose beta right-sizes Kubernetes workloads · area: observability
- [eBPF](https://ebpf.io) — Kernel technology providing the telemetry behind groundcover's right-sizing · area: observability
- [Kubernetes](https://kubernetes.io) — Orchestrator whose CPU and memory requests groundcover tunes · area: devops-infra
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent; its team lets Claude write and review about 90% of its code · area: ai-llm

## Worth learning next

- Building a harness for coding agents on a Node.js repo: fast tests, lint, type checks the agent can run itself.
- Tracking cost per completed task, not just per token, when choosing models.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1fe6da17926553)
