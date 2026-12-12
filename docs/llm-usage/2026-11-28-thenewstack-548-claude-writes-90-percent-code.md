---
title: "Claude writes 90% of its team's code"
source: "The New Stack"
date: 2026-11-28
topic: llm-usage
tags: [coding-agents, code-review, ai-assisted-development, streaming]
link: ""
gmail_thread: "1a22275451846597"
---

## Summary

The New Stack weekly update #548 centres on verifying AI-written code: how the Claude Code team lets the model write and review about 90% of its code while relying on automated checks rather than humans reviewing every change, and what reviewers should read if they stop reading most agent code. Other items compare a cheaper OpenAI model against Claude Opus on accuracy, cost and speed, discuss duplicated real-time state across Flink and Redis, AI SRE investigation workspaces, and a CNCF finding on AI adoption among cloud-native developers.

## Key takeaways

- When agents write most of the code, the engineering effort shifts to automated verification (tests, checks, gates) rather than line-by-line human review.
- Reviewers of agent-written code should focus on intent, interfaces, tests and risk areas instead of reading every diff.
- Model choice is a cost/latency/accuracy trade-off: a slightly less accurate model at under a fifth of the cost and half the time can be the better buy for many workloads.
- Real-time stacks often hold overlapping state in both a stream processor and a cache; the copy costs CPU, network hops and freshness, though it is sometimes justified.
- CNCF reports ~21.2M cloud-native developers, with about 75% using AI coding tools versus 55% of other developers.

## Links

- [Anthropic says Claude writes and reviews 90% of its team's code. The catch is how it checks the work.](https://thenewstack.io/anthropic-claude-code-verification/) — The Claude Code team lets Claude write and review about 90% of its code and verifies changes with automated checks, including browser automation and differential testing, instead of humans reading every diff. Cheap deterministic checks run before model-based review, each change records how it was verified, and engineers stay accountable.
- [If we stop reading the code, what do we read?](https://thenewstack.io/ai-agent-code-review/) — Starting from Robert "Uncle Bob" Martin saying he no longer reads 95% of his agents' code, the author argues reviewers should read intent, acceptance criteria and key decisions instead of every line. Engineers still need a mental model of the codebase and remain responsible for quality.
- [GPT-6.2 Sol vs. Claude Opus 5.5: Not as accurate, but still might be the better buy](https://thenewstack.io/gpt-6-2-sol-vs-claude-opus-5-5/) — In hands-on coding tests, Opus 5.5 was slightly more accurate, but GPT-6.2 Sol cost under a fifth as much and finished in about half the time. For example, one billing library task cost 16 cents in 94 seconds on Sol versus 97 cents in 211 seconds on Opus.
- [Can agent standards keep up with the companies building them?](https://thenewstack.io/mazin-gilbert-aaif-interview/) — Mazin Gilbert, who leads the Linux Foundation's Agentic AI Foundation, says the group must move faster than OpenAI, Anthropic and Google or become irrelevant. AAIF now hosts 10 projects, including MCP, Agent Skills, Open Responses, OpenEnv and OpenSandbox, and is weighing how many gateway projects the community needs.
- [Real-time state has a cost your memory bill won't show](https://thenewstack.io/duplicated-streaming-state-costs/) — Real-time stacks often keep overlapping state in Flink and Redis, which costs CPU, network hops and freshness, and needs care to avoid duplicate transactions. The sponsored piece says the copy is sometimes justified and presents Hazelcast as a way to process data where it is stored.
- [Groundcover Investigations lets engineers steer AI SRE agents](https://thenewstack.io/groundcover-ai-incident-investigations/) — groundcover's Investigations is a shared workspace where engineers and AI SRE agents work on production incidents together. Investigator and moderator agents test hypotheses against production data while engineers steer the inquiry and add context.
- [New CNCF report: 75% of cloud-native developers ship code with AI. Jonathan Bryce explains why.](https://thenewstack.io/cncf-developer-ai-adoption/) — Podcast with CNCF executive director Jonathan Bryce on a report counting 21.2 million cloud-native developers (41% of all developers), three-quarters of whom use AI to write code. He also discusses which CNCF projects are moving up the maturity levels.

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent; its own team relies on automated verification of Claude-written changes · area: ai-llm
- [GPT-6.2 Sol](https://openai.com) — OpenAI's cheaper model compared with Opus 5.5 on coding tasks · area: ai-llm
- [Claude Opus 5.5](https://www.anthropic.com/claude) — Anthropic's model, slightly more accurate but slower and pricier in the comparison · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io) — Agent-to-tool protocol hosted by the Agentic AI Foundation · area: ai-llm
- [Apache Flink](https://flink.apache.org) — Stream processor that often holds state duplicated in a cache · area: messaging-queues
- [Redis](https://redis.io) — In-memory store commonly paired with Flink for real-time state · area: databases-orms
- [Hazelcast](https://hazelcast.com) — Real-time data platform presented as a way to process data where it is stored · area: databases-orms
- [groundcover](https://www.groundcover.com) — Observability platform whose Investigations workspace pairs engineers with AI SRE agents · area: observability

## Worth learning next

- Building verification gates (contract tests, property tests, CI policies) that make agent-written Node.js changes safe to merge.
- Running a small internal eval to compare models on your own coding tasks by cost, latency and accuracy.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a22275451846597)
