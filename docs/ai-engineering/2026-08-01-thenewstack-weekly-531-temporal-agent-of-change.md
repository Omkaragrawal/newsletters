---
title: "Help your team experiment safely with AI"
source: "The New Stack"
date: 2026-08-01
topic: ai-engineering
tags: [ai-spend, durable-execution, agent-runtime, ai-slop, kubernetes, weekly-digest]
link: "https://info.thenewstack.io/tns-weekly-update-531"
gmail_thread: "19fbd7165a666659"
---

## Summary

The New Stack's weekly update, issue 531. The lead is an interview with
Temporal CEO Samar Abbas: Temporal raised its own AI spend about 5x and
revenue doubled, but he admits there is no proof the two are linked, and the
talk covers coding agents, cost controls, AI slop and durable execution as
the reliability layer for agents. The essential reads cover platform security
for AI-written code, OpenAI and Elastic's enterprise context work, IBM's
quantum-advantage verification problem, agent runtimes, running databases on
Kubernetes, and a post-mortem of a pipeline that poisoned its own vector store.

## Key takeaways

- Measure AI spend against customer outcomes, not team speed: Temporal grew AI spend about 5x while revenue doubled, and its CEO still cannot show the two are connected.
- AI-written code outpaces security controls; platform teams are adding AI bills of materials (models, datasets, third-party APIs) and eBPF runtime shields because average remediation still takes about 55 days.
- Production agents need a runtime, not just a model: fast startup, durable state, isolation and security decide whether agents work.
- "You build it, you run it" breaks down for stateful databases on Kubernetes; platform teams should automate Postgres, Redis and OpenSearch operations rather than leave them to app teams.
- When an autonomous pipeline writes LLM output back into its own vector store, hallucinations compound silently; deterministic validation code beats prompt tweaks as the fix.

## Links

### Lead story

- [Temporal's agent of change: interview with CEO Samar Abbas](https://thenewstack.io/temporal-ai-adoption-durable-execution/) — How Temporal turned AI on its own company: 5x AI spend, doubled revenue, coding agents, cost controls, avoiding AI slop, and betting on durable execution as the agent-era reliability layer. (not read: fetch limit)
- [Lanai token tuner and "tokenmaxxing"](https://thenewstack.io/lanai-token-tuner-tokenmaxxing/) — Linked from the lead on the difficulty of telling whether AI spend pays off; covers tooling to watch and tune token use. (not read: fetch limit)
- [AI code review and self-review](https://thenewstack.io/ai-code-review-self-review/) — Linked from the lead on drowning in AI slop; about review practices for AI-generated code. (not read: fetch limit)
- [Vibe coding and context debt](https://thenewstack.io/vibe-coding-context-debt/) — Linked from the lead; about the hidden cost of code produced without durable context. (not read: fetch limit)

### TNS essential reads

- [AI-generated software is forcing yet another platform rethink](https://thenewstack.io/ai-code-security-platforms/) — AI-written code is moving faster than security safeguards, so platform teams are adopting AI bills of materials for model weights, datasets and third-party APIs; with AI able to find and chain exploits and fixes taking about 55 days, eBPF runtime shields and fast-patching platforms are the recommended stopgaps.
- [Voice AI, OpenAI and Anthropic](https://thenewstack.io/voice-ai-openai-anthropic/) — Linked alongside the platform piece; on the voice AI race between the big labs. (not read: fetch limit)
- [OpenAI and Elastic are tackling the AI problem enterprises can't ignore](https://thenewstack.io/openai-elastic-enterprise-context/) — The two firms deepened their partnership so enterprise agents get secure context from Elastic data, better observability, and faster evidence-based threat response. (not read: fetch limit)
- [IBM says quantum computers are getting harder to verify. That's progress.](https://thenewstack.io/ibm-quantum-advantage-verification/) — IBM reports three experiments showing quantum advantage over tested classical methods, raising the question of how to trust results no classical machine can check. (not read: fetch limit)
- [The rise of the agent runtime: the compute platform behind production agents](https://thenewstack.io/agent-runtime-application-server/) — Argues the runtime (fast startup, durable state, security, isolation) matters more than model choice for working agents, much as the application server did for web apps. (not read: fetch limit)
- [Kubernetes made deploying easy. Nobody warned you about the databases.](https://thenewstack.io/kubernetes-database-operations-platform/) — Why "you build it, you run it" fails for databases on Kubernetes, and how platform engineering can automate Postgres, Redis and OpenSearch operations. (not read: fetch limit)
- [The "silent hallucination" loop: how our autonomous data pipeline poisoned its own vector store](https://thenewstack.io/silent-llm-hallucination-loop/) — A post-mortem of an AI pipeline that wrote hallucinated content back into its vector store, and why deterministic code checks beat prompt fixes. (not read: fetch limit)

### Episode and quote

- [What comes after attention? This startup says it already knows](https://thenewstack.io/subquadratic-sparse-attention-no-attention/) — Subquadratic's CTO Alex Whedon on a model claiming 1,000x less compute at long context and the "zero attention" architecture he expects to replace it. (not read: fetch limit)
- ["The beast needs a cage": Burp and agentic pentesting](https://thenewstack.io/burp-agentic-pentesting-control-layer/) — PortSwigger's Dafydd Stuttard on putting a control layer around agentic penetration testing. (not read: fetch limit)

## Packages and tools

- [Temporal](https://github.com/temporalio/temporal) — Durable execution platform for reliable workflows and long-running agents. · area: devops-infra
- [OpenSearch](https://github.com/opensearch-project/OpenSearch) — Open-source search and analytics engine, used here for observability and agent evaluation. · area: observability
- [OpenTelemetry](https://opentelemetry.io/) — Vendor-neutral standard for traces, metrics and logs. · area: observability
- [Burp Suite](https://portswigger.net/burp) — Web security testing toolkit from PortSwigger. · area: security
- [Elasticsearch](https://github.com/elastic/elasticsearch) — Search engine that OpenAI is pairing with for enterprise agent context. · area: databases-orms

## Worth learning next

- Durable execution (Temporal workflows) as the backbone for long-running agents and webhook pipelines in Node.js.
- Running stateful services on Kubernetes with operators (Postgres, Redis) and what to automate first.
- Guarding RAG write paths: validating LLM output before it lands in a vector store.

## Source

- Issue on the web: https://info.thenewstack.io/tns-weekly-update-531
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fbd7165a666659)
