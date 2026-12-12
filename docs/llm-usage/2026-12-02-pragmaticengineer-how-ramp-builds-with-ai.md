---
title: "How Ramp builds with AI"
source: "The Pragmatic Engineer"
date: 2026-12-02
topic: llm-usage
tags: [coding-agents, ai-code-review, llm-cost, inference, engineering-culture]
link: "https://newsletter.pragmaticengineer.com/p/how-ramp-builds-with-ai"
gmail_thread: "1a237b4ebbb496a4"
---

## Summary

Podcast notes with Ramp's CTO and Head of Applied AI on how the fintech built its own AI infrastructure: an in-house coding agent and cloud dev environment (Inspect), a managed agent platform (Laminar), a model router, and agent-driven code review. The 12 takeaways cover model routing and cost control, how AI review is set up, why they stopped fine-tuning, and how team structure and performance reviews are changing.

## Key takeaways

- The CTO merges 100-300 PRs a month, many from coding-agent automations doing work that used to be delegated.
- Mix of frontier API providers plus self-hosted smaller models (embeddings, re-rankers, small LLMs on SGLang/vLLM) on managed and cloud GPUs.
- Flex/batch-style tiers without guaranteed time-to-first-token are effectively half price off-peak; Ramp switches to them automatically.
- AI spend is long-tailed: a few features/users/models drive most cost, so a handful of targeted changes (e.g. routing to a much cheaper model) beat many small tweaks.
- AI code review thoroughness trades off against token spend; "Review Buddy" (reviews) and "Stamp Buddy" (decides if a human is needed) are the same agent in different setups.
- They stopped most fine-tuning: it has to be redone per model generation, muddies what data went in, and can push models out of distribution. Kept only for high-volume, durable-edge cases.
- No engineering manager role; player/coach leads who code. Performance reviews weight business impact over PR counts.

## Links

- [How Ramp builds with AI (YouTube episode)](https://www.youtube.com/watch?v=wFj0jbgSJmU) — The full video with Ramp's CTO and Head of Applied AI, with chapters on model choice, fine-tuning, Laminar, Ramp Router, cost cutting, agent code review, oncall, Glass and hiring. (summary from the article)
- [Roll the Calls by Ari Emanuel](https://www.penguinrandomhouse.com/books/835662/roll-the-calls-by-ari-emanuel/) — The book recommended by Veeral Patel at the end of the episode. (summary from the article)
- [Ramp's acquisition of Cohere.io](https://ramp.com/blog/welcome-cohere) — Ramp's announcement that it acquired the support-automation startup whose team went on to lead applied AI work. (summary from the article)
- [Why We Built Our Own Background Agent](https://engineering.ramp.com/post/why-we-built-our-background-agent) — Ramp's engineering post on building Inspect, its own background coding agent, to speed up its engineering work; the agent is now offered to outside teams in early access.
- [Building Laminar: Ramp's Managed Agents Platform](https://builders.ramp.com/post/building-laminar) — Explains how Ramp tried existing agent platforms and then chose to build and own its agent loop in Laminar, its in-house harness and managed agents platform.
- [How we built OCA, our AI on-call assistant](https://builders.ramp.com/post/how-we-built-oca-our-ai-on-call-assistant) — Describes Ramp's on-call assistant, which investigates incidents, suggests next steps, posts updates in Slack, answers follow-ups and drafts code fixes.
- [Introducing Router.com](https://ramp.com/blog/router-launch/) — Launch post for Ramp's Router as an external product: one API to reach, evaluate and route between models, with strategies such as cheaper flex tiers, shadow testing, benchmark-based picks and NVIDIA's Switchyard, credited with cutting Ramp's own AI bill by 30-40%.
- [Introducing Glass: Learn things once](https://ramp.com/blog/introducing-glass) — Ramp's co-CEO introduces Glass, an AI workspace that turns one person's best prompts and workflows into shared company skills, prompted by a week with $1.5 million of token spend.
- [Ramp AI Index](https://ramp.com/data/ai-index) — Ramp's public data series on business adoption of AI, based on its card and bill-pay data. (summary from the article)
- [OpenAI Structured Outputs](https://platform.openai.com/docs/guides/structured-outputs) — OpenAI's guide to forcing model responses to match a JSON schema, listed among the technologies Ramp relies on. (summary from the article)
- [Agent Skills](https://agentskills.io/) — The open format for packaging reusable instructions and scripts as skills that agents load on demand, listed in the episode's references. (summary from the article)

## Packages and tools

- [SGLang](https://github.com/sgl-project/sglang) — Fast serving framework for LLMs and vision models; one of the two engines Ramp uses to self-host smaller models. · area: ai-llm
- [vLLM](https://vllm.ai/) — High-throughput LLM inference and serving engine; Ramp's other engine for embeddings, re-rankers and small LLMs. · area: ai-llm
- [Ramp Router](https://router.com/) — Ramp's model router with provider fallback, per-team spend tracking and cost-aware routing, now sold externally. · area: ai-llm
- [Laminar](https://builders.ramp.com/post/building-laminar) — Ramp's in-house managed agent platform. · area: ai-llm
- [Ramp Inspect](https://inspect.com) — Ramp's coding harness and cloud dev environment for background agents. · area: ai-llm
- [Ramp Glass](https://ramp.com/glass) — Company-wide AI workspace that shares skills across employees. · area: ai-llm
- [Ramp Labs](https://labs.ramp.com/) — Ramp's research group that publishes findings on model choice. · area: ai-llm
- [Jev AI](https://jevai.net/) — Decision API named in the episode's references. · area: ai-llm
- [Gong](https://www.gong.io/) — Sales conversation intelligence tool named in the references. · area: utilities
- [CodeRabbit](https://www.coderabbit.ai/) — AI code review service named in the references. · area: ai-llm
- [NVIDIA NeMo Switchyard](https://github.com/NVIDIA-NeMo/Switchyard) — NVIDIA project for routing requests between models, offered as a Router strategy. · area: ai-llm
- [Modal](https://modal.com/) — Serverless GPU and compute cloud Ramp uses as a vendor. · area: devops-infra
- [Modal Sandboxes](https://modal.com/docs/guide/sandbox) — Isolated containers for running untrusted or agent-generated code. · area: security
- [OpenCode](https://opencode.ai/) — Open-source terminal coding agent. · area: ai-llm
- [Cloudflare Workers](https://developers.cloudflare.com/workers/) — Serverless edge compute platform listed among the technologies. · area: devops-infra
- [Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview) — Anthropic's hosted agent harness, referenced as a comparable managed platform. · area: ai-llm
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) — Protocol for connecting agents to tools and data. · area: ai-llm

## Worth learning next

- Building an LLM gateway/router in Node.js with provider failover and per-feature cost tracking.
- vLLM or SGLang for self-hosting embedding and re-ranking models.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/how-ramp-builds-with-ai
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a237b4ebbb496a4)
