---
title: "50 experiments, 0 humans, 1 wild week"
source: "The New Stack"
date: 2026-03-20
topic: ai-engineering
tags: [digest, mcp, context-window, coding-agents, openclaw]
link: ""
gmail_thread: "19d0b557e87c0c1f"
---

## Summary

The New Stack's weekly issue 512, led by editor Nick Lucchesi's week in review. The most-read story was Karpathy's autoresearch, a 630-line Python script that ran 50 experiments overnight on one GPU with no human input. Next came Anthropic dropping the long-context surcharge for Claude Opus 4.6 and Sonnet 4.6, so 1M-token windows now bill at standard rates, then a piece on MCP's four biggest production pains and a beginner's guide to vibe coding. Reader favourites cover OpenAI's GPT-5.4 mini and nano for subagents, a Harvard study of 187,000 developers using Copilot, Featherless's Managed OpenClaw, and NVIDIA's Nemotron coalition. Also featured: an episode with the OutSystems CEO on why agents alone fail in production, and roadmap.sh's new vibe-coding roadmap.

## Key takeaways

- 1M-token context on Claude Opus 4.6 and Sonnet 4.6 now costs the standard per-token rate, which changes the cost maths for whole-repo or long-document prompts versus retrieval.
- Small models are now built to be delegated to: GPT-5.4 mini and nano come close to GPT-5.4 on coding benchmarks at a fraction of the cost, aimed at subagents rather than solo use.
- In a Harvard study of 187,000 developers, Copilot raised time spent coding by 12.4% and cut project-management work by 24.9%, so the tool changes how engineers spend their time, not only how fast they type.
- Production agents work best mixed with APIs, deterministic workflows and human oversight; agents on their own rarely deliver ROI (OutSystems CEO).
- MCP's main production pains are expected to be addressed on the 2026 roadmap, so check the spec's progress before building workarounds.

## Links

### Week in review

- [Karpathy's autoresearch runs 50 experiments overnight (Janakiram MSV)](https://thenewstack.io/?p=22817055) — The week's most-read story: a 630-line script that let an agent run 50 ML experiments on one GPU without a human. (not read: fetch limit)
- [Anthropic drops the long-context surcharge (Paul Sawers)](https://thenewstack.io/claude-million-token-pricing/) — 1M-token context windows for Opus 4.6 and Sonnet 4.6 now billed at standard per-token rates. (not read: fetch limit)
- Tower, a startup by ex-Snowflake engineers tackling a data-engineering blind spot (Paul Sawers). (not read: link not resolved)
- [MCP's biggest growing pains for production use will soon be solved](https://thenewstack.io/model-context-protocol-roadmap-2026/) — The four main production problems with MCP and what the 2026 roadmap plans to fix. (not read: fetch limit)
- A beginner's guide to vibe coding (Jessica Wachtel) — The top-five story with the longest average read time. (not read: link not resolved)
- OutSystems CEO on how enterprises can adopt vibe coding (The New Stack Agents podcast) — Woodson Martin on combining agents, APIs, workflows and human oversight. (not read: link not resolved)

### Reader favourites

- [OpenAI's GPT-5.4 mini and nano are built for the subagent era](https://thenewstack.io/gpt-54-nano-mini/) — Smaller models that approach GPT-5.4 on coding at lower cost, designed to be delegated to. (not read: fetch limit)
- [GitHub Copilot's effect on collaboration has stunned researchers](https://thenewstack.io/copilot-reshapes-developer-work/) — A Harvard study of 187,000 developers: 12.4% more coding time, 24.9% less project management. (not read: fetch limit)
- [Managed OpenClaw bids to kill the hidden token tax on AI agents](https://thenewstack.io/managed-openclaw-serverless-agents/) — Featherless's serverless OpenClaw platform with flat-fee inference. (not read: fetch limit)
- Nvidia brings together AI labs to build the next generation of open base models — The Nemotron coalition's shared base model for Nemotron 4. (not read: link not resolved)
- Why AI-driven operations push governance from a compliance issue to an operational priority. (not read: link not resolved)

### Partner spotlight

- Vibe Code with AI roadmap (roadmap.sh) — A guide to moving from manual coding to directing agents while you own architecture and product decisions. (not read: link not resolved)

## Packages and tools

- [autoresearch](https://github.com/karpathy/autoresearch) — Karpathy's autonomous experiment loop · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Local agent daemon; Featherless now offers a managed, flat-fee version · area: ai-llm

## Worth learning next

- Re-run the cost comparison for one long-document workflow: full 1M-token context versus RAG, now that the surcharge is gone.
- Try a small model (mini/nano class) as a subagent for a narrow task such as log triage, with a larger model only as coordinator.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d0b557e87c0c1f)
