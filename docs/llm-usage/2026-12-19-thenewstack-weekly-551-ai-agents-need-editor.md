---
title: "The New Stack Weekly #551: AI agents need an editor"
source: "The New Stack"
date: 2026-12-19
topic: llm-usage
tags: [coding-agents, agent-harness, ai-testing, human-in-the-loop, digest]
link: ""
gmail_thread: "1a28eec69dffc406"
---

## Summary

The New Stack's weekly round-up, themed on "less is more" for coding agents. The lead stories are Freehand, a research agent harness that gives the model a single tool (Bash) and beat Claude Code and Codex on a coding benchmark, and OpenCode's persistent JavaScript REPL to stop agents rewriting the same code repeatedly. Other reads cover an AI security model that found 100+ zero-days, a cheap DeepSeek model with parallel tool calls, GitHub's Noodles workspace for teams and agents, GPU inventory at TensorWave, AI-generated tests that pass while apps break, and policy-gated agent actions on Kubernetes. Webinar promos and the sponsor slot are left out.

## Key takeaways

- Heavier harnesses aren't automatically better: Freehand gave its agent only Bash and still outperformed mainstream harnesses on a coding benchmark, a hint that much harness tooling is overhead.
- Agents waste effort re-writing the same helper code; a persistent REPL that keeps state between steps (OpenCode's approach) lets them build on earlier work instead.
- AI-generated end-to-end tests can stay green while the app is broken; write outcome-first checks in plain language that assert what the user should see, not what the code did.
- Gate agent actions by risk: let low-risk actions run automatically, require human sign-off for irreversible ones (like deleting a customer record), and put a gateway between the agent and its MCP tools that checks each call against policy.
- Inventory is infrastructure: a single dragged spreadsheet row put a failed GPU back into production at TensorWave, which moved to NetBox as its source of truth.

## Links

- [Microsoft researchers' Freehand agent harness](https://thenewstack.io/microsoft-freehand-agent-harness/) — An experimental open-source harness from Microsoft and three Chinese universities that limits the agent to Bash and beat Claude Code and Codex on a coding benchmark. (not read: from issue text)
- [OpenCode's persistent JavaScript REPL](https://thenewstack.io/opencode-persistent-javascript-repl/) — OpenCode's work on a persistent REPL so agents stop writing the same code over and over. (not read: from issue text)
- [Frederic Lardinois named editor-in-chief](https://thenewstack.io/frederic-lardinois-editor-in-chief/) — Editorial change at The New Stack from January 1. (not read: from issue text)
- [Google gave researchers 48 hours with Gemini Titanium](https://thenewstack.io/gemini-titanium-cybersecurity-model/) — The week's most-read story: Google's cybersecurity model helped researchers find more than 100 zero-days in 48 hours. (not read: from issue text)
- [Google Antigravity orchestration terms](https://thenewstack.io/google-antigravity-orchestration-terms/) — An image-only link in the issue about Google Antigravity's orchestration terms; no blurb given. (not read: from issue text)
- [DeepSeek's cheapest model beats bigger models on a coding benchmark](https://thenewstack.io/deepseek-flash-parallel-calls/) — DeepSeek V4.1-Flash-1214 adds parallel tool calls and a higher Terminal-Bench score at an unchanged API price. (not read: from issue text)
- [GitHub Noodles, a shared workspace for developers and coding agents](https://thenewstack.io/github-noodles-coding-agents/) — Invite-only preview that keeps a team's plans, prototypes and decisions next to the code so agents can see the reasoning. (not read: from issue text)
- [From AI experiment to enterprise infrastructure: rethinking the database](https://thenewstack.io/yugabyte-postgres-ai-agents/) — Yugabyte combines serverless Postgres, distributed SQL and persistent context so agentic apps can scale without replatforming. (not read: from issue text)
- [The 4 a.m. lesson from TensorWave's climb past 10,000 GPUs](https://thenewstack.io/tensorwave-netbox-gpu-infrastructure/) — A spreadsheet error put a failed GPU back in service; TensorWave adopted NetBox overnight as it scales toward 100,000 GPUs. (not read: from issue text)
- [InfluxDB 3 Cloud handles the hardest time series workloads](https://thenewstack.io/influxdb-3-cloud-azure/) — InfluxDB 3 Cloud is now generally available on AWS and, for the first time, Azure. (not read: from issue text)
- [AI-generated tests: when they verify and when they lie](https://thenewstack.io/ai-generated-tests-false-passes/) — Why AI-written end-to-end tests stay green when apps break, and how outcome-first plain-English checks catch silent bugs. (not read: from issue text)
- [What keeps CTOs up at night? An AI agent's next move](https://thenewstack.io/kubernetes-ai-agent-approvals/) — KubeCon interview with Nutanix's cloud-native CTO on human approval for high-impact agent actions and an agent gateway that checks MCP tool calls against policy. (not read: from issue text)
- [Why an AI agent's first fix failed its test (PipelineSleuth)](https://towardsdatascience.com/why-an-ai-agents-first-fix-failed-its-test-pipelinesleuth/) — Video on a pipeline-debugging agent that uses 10 diagnostic tools, never patches the original project and tests each fix in a locked-down Docker container. (not read: from issue text)
- [Factory workstreams for coding agents](https://thenewstack.io/factory-workstreams-coding-agents/) — Context for the quote of the week: most coding agents are built for one developer and one agent, which isn't how large enterprises build software. (not read: from issue text)

## Packages and tools

- [OpenCode](https://opencode.ai/) — Open-source coding agent adding a persistent JavaScript REPL. · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Coding agent that Freehand outperformed on the benchmark cited. · area: ai-llm
- [Codex](https://openai.com/codex/) — OpenAI coding agent, the other benchmark comparison. · area: ai-llm
- [NetBox](https://netboxlabs.com/) — Infrastructure source-of-truth (DCIM/IPAM) used by TensorWave to track GPUs. · area: devops-infra
- [InfluxDB](https://www.influxdata.com/) — Time series database; InfluxDB 3 Cloud now on AWS and Azure. · area: databases-orms
- [YugabyteDB](https://www.yugabyte.com/) — Distributed SQL database with a Postgres-compatible API. · area: databases-orms

## Worth learning next

- Build a minimal Bash-only agent loop and compare it with a full harness on your own repo tasks.
- Policy-gated tool calls for agents: an MCP gateway that allows, denies or escalates each call based on risk.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a28eec69dffc406)
