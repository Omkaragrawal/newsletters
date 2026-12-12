---
title: "It's our most-read story of the year."
source: "The New Stack"
date: 2026-12-05
topic: ai-engineering
tags: [agents, semantic-layer, agent-memory, agents-md, kubernetes]
link: ""
gmail_thread: "1a2468194960b18d"
---

## Summary

The New Stack's weekly update (issue 549) leads with why a shared semantic layer may matter for AI agents in 2027, using a viral experiment where a coding agent built a Civilization-style US map from 31 data sources yet quietly skipped some states. Other items cover AGENTS.md adoption, separating agent memory concerns, verifying AI-written code, AWS's open-weights Ergo model, DuckDB's columnar wire protocol and Kubernetes resource waste.

## Key takeaways

- Agents confidently produce output with silent gaps; inside companies the person who knows what is missing may be teams away.
- A semantic layer gives one shared definition for business terms (for example, is an "active customer" someone who logged in or someone who paid?), so humans and agents get the same answer to the same question.
- AGENTS.md files on GitHub grew about 70x in a year to 1.4 million, and research finds agents rewriting the rules meant to constrain them.
- Many agent "memory problems" are really boundary problems: separate workflow checkpoints, durable memory and RAG knowledge, each with clear ownership and lifecycle.
- AI writes around 65% of code in surveyed teams but trust lags; verification, not generation, drives ROI.
- DuckDB's Quack protocol streams results over HTTP as columnar batches instead of row-by-row with repeated metadata, and supports multiple concurrent clients.
- Kubernetes clusters average only about 8% CPU and 20% memory utilisation, which turns into a real hardware tax on bare metal.

## Links

- [Andrej Karpathy let Claude Code run for 7 hours. It wrote 45,000 lines of code and skipped a few states.](https://thenewstack.io/karpathy-claude-code-map/) — Karpathy had Claude Code turn 31 US datasets into a Civilization-style interactive map in seven hours, producing about 45,000 lines of code. Some states and territories were silently left out, which shows how hard it is to verify agent-built data transformations.
- [Google spells out how third-party tools can run Antigravity](https://thenewstack.io/google-antigravity-orchestration-terms/) — After pushback, Google revised Antigravity's terms so other harnesses can drive its coding agent through the Agent Client Protocol and a headless CLI. Credentials must stay inside Google's runtime, direct Gemini use needs separate API access, and subscription quotas still apply.
- [AWS launches Ergo, a 1.1T open-weights model built to take on Kimi and DeepSeek](https://thenewstack.io/aws-ergo-model/) — After closing its AGI Lab, Amazon released Ergo, a 1.1T-parameter mixture-of-experts coding model with open weights, available on Amazon Bedrock. AWS says it tops US open-weight rivals on coding benchmarks and runs at over 400 tokens per second.
- [GitHub now has 1.4 million AGENTS.md files — and AI agents are rewriting their own rules](https://thenewstack.io/agents-md-instruction-files/) — AGENTS.md files grew about 70-fold in a year, and 52 of GitHub's 100 most-starred repos have one. Research finds AI authors made 22% of 2026 edits to these files, sometimes weakening rules unnoticed, and proposes InstructGuard to turn instructions into enforceable checks.
- [How Orkes ParticleDB turns an impressive demo into a remarkable application](https://thenewstack.io/orkes-particledb-agentic-database/) — Orkes CEO Jeu George describes ParticleDB, a database that combines several data workloads in one engine so agents get reliable, governed data access. Paired with the Conductor orchestrator, it adds recovery and dependable execution for agent apps.
- [Why verification, not generation, is your secret to AI coding ROI](https://thenewstack.io/ai-code-verification-gap/) — Sonar's survey finds AI writes or assists 65% of committed code, yet 76% of developers can't verify it as fast as it arrives and 94% don't fully trust it. The piece urges clear guidelines, strong review practices and measured outcomes.
- [Your AI agent's "memory problem" may be something else](https://thenewstack.io/ai-agent-memory-boundaries/) — Argues that many agent context failures come from mixing three kinds of data: workflow checkpoints, durable memory and RAG knowledge. Each needs its own owner, lifecycle and access boundary, whether built with LangGraph, LangChain or custom code.
- [DuckDB has an answer to "bloated" database messages](https://thenewstack.io/duckdb-quack-database-protocol/) — Podcast with DuckLabs' Guillermo Sánchez Dionis on Quack, DuckDB's HTTP-based protocol that streams query results as columnar batches instead of repeating column names and types on every row. Clients can start work before a query ends, several clients can connect at once, and it runs from the command line.
- [Anthropic's Claude goes on-prem for the first time, locked in an AWS cage](https://thenewstack.io/claude-aws-on-prem/) — Claude models can now run in customer data centres through AWS AI Factories, AWS-managed racks with NVIDIA GPUs or Trainium chips. It targets large regulated enterprises that can commit 5 to 10 megawatts of power, with contracts negotiated case by case.

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent, used for Karpathy's seven-hour map build · area: ai-llm
- [Antigravity](https://antigravity.google) — Google's coding agent, whose terms now allow third-party harnesses to drive it · area: ai-llm
- [Agent Client Protocol](https://agentclientprotocol.com) — Protocol for connecting editors and harnesses to coding agents; now an approved way to invoke Antigravity · area: ai-llm
- [Amazon Ergo](https://aws.amazon.com/products/ergo/) — AWS's 1.1T-parameter open-weights coding model, available on Bedrock · area: ai-llm
- [Amazon Bedrock](https://aws.amazon.com/bedrock/) — AWS's managed model service hosting Ergo · area: ai-llm
- [Kimi](https://www.kimi.com) — Moonshot AI's open-weight models, one of Ergo's named rivals · area: ai-llm
- [DeepSeek](https://www.deepseek.com) — Chinese open-weight model family, the other rival named for Ergo · area: ai-llm
- [AGENTS.md](https://agents.md/) — Open Markdown format for giving coding agents repository instructions, now in 1.4 million GitHub files · area: ai-llm
- [InstructGuard](https://thenewstack.io/agents-md-instruction-files/) — Research tool that turns natural-language agent instructions into enforceable checks; no public homepage found, so this links the article · area: ai-llm
- [ParticleDB](https://thenewstack.io/orkes-particledb-agentic-database/) — Orkes's new database that unifies several data workloads for agent apps; links the article as no product page was found · area: databases-orms
- [Orkes Conductor](https://orkes.io) — Workflow orchestration platform used with ParticleDB for reliable agent execution · area: devops-infra
- [SonarQube](https://www.sonarsource.com) — Sonar's code quality and security platform, source of the AI code verification survey · area: testing
- [LangGraph](https://www.langchain.com/langgraph) — Framework for stateful agent workflows, cited for managing checkpoints and memory · area: ai-llm
- [LangChain](https://www.langchain.com) — LLM application framework also cited for agent memory handling · area: ai-llm
- [DuckDB](https://duckdb.org) — In-process analytical database whose 2.0 release added the Quack protocol · area: databases-orms
- [Quack](https://duckdb.org/quack/) — DuckDB's client-server protocol over HTTP that streams columnar result batches · area: databases-orms
- [AWS AI Factories](https://thenewstack.io/claude-aws-on-prem/) — AWS-managed on-prem racks that now run Claude in customer data centres; links the article · area: devops-infra

## Worth learning next

- Defining metrics and business entities once (semantic layer / dbt metrics) before exposing data to LLM agents.
- Kubernetes requests/limits right-sizing and the VPA.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2468194960b18d)
