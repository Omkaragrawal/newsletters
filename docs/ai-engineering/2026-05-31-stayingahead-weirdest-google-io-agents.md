---
title: "weirdest i/o ever"
source: "Staying Ahead"
date: 2026-05-31
topic: ai-engineering
tags: [ai-agents, gemini, background-agents, ai-news, agent-platform]
link: "https://newsletter.stayingahead.com/p/weirdest-i-o-ever"
gmail_thread: "19e7e4b077b5143a"
---

## Summary

A recap of Google I/O 2026, framed around the flat audience reaction to a keynote that shipped about 11 agents. Consumer launches include Spark (a personal agent on Google-hosted cloud VMs that keeps working while your devices are off), Daily Brief (an overnight digest of inbox, calendar and tasks), background Information Agents in Search, Universal Cart across Search, Gemini, YouTube and Gmail, a multi-step Flow Agent, voice agents in Gmail, Docs and Keep, and Android Halo, a status-bar glow showing agent progress. For developers: Antigravity 2.0 as a standalone agent-first IDE, Managed Agents in the Gemini API, and an Android Migration Agent. The author's view is that the products are promising but Google framed them with token charts instead of everyday use.

## Key takeaways

- Managed Agents in the Gemini API give one call a remote Linux sandbox where the agent runs code, manages files and browses, with capabilities declared in markdown files such as `AGENTS.md` and `SKILL.md`, removing most orchestration code.
- The interface shift: agents run in the background on cloud VMs and surface results, instead of a chat window you open; this only works with deep access to inbox, calendar and purchases, which is the real adoption question.
- Android Halo is a notable design choice: it admits users need to check what agents are doing and gives a passive progress indicator.
- Antigravity 2.0 runs several agents in parallel, each in its own sandboxed terminal with credential masking.
- Universal Cart puts Google in both discovery and purchase for online shopping, a direct threat to Amazon.

## Links

- [Google I/O 2026: all our announcements](https://blog.google/innovation-and-ai/technology/ai/google-io-2026-all-our-announcements/) — Google's roundup of everything launched at I/O, from Spark and Daily Brief to developer tools. (not read: fetch limit)
- [Manus Scheduled Tasks docs](https://manus.im/docs/features/scheduled-tasks) — How to run the Manus agent on recurring timers with results sent to email, a file or an app, and pick which agent runs each task. (not read: fetch limit)

## Packages and tools

- [Manus](https://manus.im/docs/features/scheduled-tasks) — Autonomous agent with scheduled recurring tasks and per-task agent choice. · area: ai-llm
- [Polarity](https://www.polarity.so/) — Eval infrastructure that runs each agent task in an isolated Docker sandbox with real Postgres, Redis and S3, then scores it against behaviour rules. · area: testing
- [LobeHub](https://lobehub.com/) — Workspace for hiring, scheduling and running teams of agents across GPT, Claude, Gemini and DeepSeek; grew out of LobeChat. · area: ai-llm
- [Antigravity](https://antigravity.google) — Google's agent-first IDE, now a standalone desktop app with parallel sandboxed agents. · area: ai-llm
- [Gemini API](https://ai.google.dev) — Adds Managed Agents: a remote sandbox per call, configured with AGENTS.md and SKILL.md. · area: ai-llm

## Worth learning next

- Compare Gemini Managed Agents with Claude's and OpenAI's hosted agent sandboxes for running untrusted tool code.
- Try sandboxed agent evals with real backing services (Postgres, Redis) instead of mocks.

## Source

- Issue on the web: https://newsletter.stayingahead.com/p/weirdest-i-o-ever
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e7e4b077b5143a)
