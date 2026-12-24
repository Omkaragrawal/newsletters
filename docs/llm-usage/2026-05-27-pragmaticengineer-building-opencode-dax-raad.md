---
title: "Building OpenCode with Dax Raad"
source: "The Pragmatic Engineer"
date: 2026-05-27
topic: llm-usage
tags: [coding-agents, opencode, tech-debt, engineering-leadership, open-source]
link: "https://newsletter.pragmaticengineer.com/p/opencode"
gmail_thread: "19e6a3657528d136"
---

## Summary

Gergely Orosz interviews Dax Raad, co-founder of OpenCode, the open-source AI coding harness that grew from about 650,000 to nearly 8 million monthly users (about 1M daily) in a few months. They cover why OpenCode won by claiming the open-source position rather than by shipping faster, how Anthropic blocking Claude Code integration pushed it into partnerships with OpenAI and other providers, and why inference is profitable while GPUs are the bottleneck. Much of the episode is Dax's scepticism: AI makes typing code easier but not the thinking, teams cash out gains as time rather than output, and AI-generated "slop" is a leadership problem. Gergely lists 14 takeaways from the conversation.

## Key takeaways

- AI gains show up as time, not output, unless incentives change: most engineers do the same work faster and go home earlier, while vendors sell CFOs on more output. Plan for flat output unless you change how people are motivated and rewarded.
- Agents hide the guilt of hacks: before AI, writing the same hack three times pushed you to refactor; now the agent writes it silently and tech debt grows unnoticed.
- The flip side: refactors are cheap now, so pay down more debt, for example by asking an agent to apply a new pattern across the whole codebase.
- Old "enterprise" patterns (DDD, verbose design patterns) are worth bringing back because agents, like junior engineers, need strong guardrails, and the typing cost no longer matters.
- Shipping a feature for every complaint produces a Frankenstein product; every feature must be supported forever, so thinking about what to build still beats unfocused prototyping before product-market fit.
- Dax's thinking/doing split moved only from 95/5 to 96/4 with AI: a real improvement in doing, but the job feels as hard as ever.
- Positioning beat execution: no coding agent had claimed the open-source category, so OpenCode took it with a good-enough harness first and improved quality once it had share.
- Career hedge: solid engineering plus deep domain expertise in one industry.

## Links

### Pragmatic Engineer deep dives

- [How Claude Code is built](https://newsletter.pragmaticengineer.com/p/how-claude-code-is-built) — Earlier deep dive on Claude Code's architecture and team. (not read: fetch limit)
- [How Codex is built](https://newsletter.pragmaticengineer.com/p/how-codex-is-built) — Inside OpenAI's Codex agent. (not read: fetch limit)
- [Real-world engineering challenges: building Cursor](https://newsletter.pragmaticengineer.com/p/cursor) — How Cursor's team builds and scales the editor. (not read: fetch limit)
- [The AI Engineering stack](https://newsletter.pragmaticengineer.com/p/the-ai-engineering-stack) — Overview of the layers of building with LLMs. (not read: fetch limit)
- [How Uber uses AI for development: inside look](https://newsletter.pragmaticengineer.com/p/how-uber-uses-ai-for-development) — Uber's internal AI developer tooling. (not read: fetch limit)

### Mentioned in the episode

- [The history of servers, the cloud, and what's next – with Oxide](https://newsletter.pragmaticengineer.com/p/the-history-of-servers-the-cloud) — Earlier episode referenced on the economics of compute. (not read: fetch limit)
- [From IDEs to AI Agents with Steve Yegge](https://newsletter.pragmaticengineer.com/p/from-ides-to-ai-agents-with-steve) — Earlier episode on the shift from editors to agents. (not read: fetch limit)
- [TDD, AI agents and coding with Kent Beck](https://newsletter.pragmaticengineer.com/p/tdd-ai-agents-and-coding-with-kent) — Kent Beck on test-driven development with agents. (not read: fetch limit)
- [How AI will change software engineering – with Martin Fowler](https://newsletter.pragmaticengineer.com/p/martin-fowler) — Martin Fowler's view on AI and the craft. (not read: fetch limit)
- [The third golden age of software engineering – with Grady Booch](https://newsletter.pragmaticengineer.com/p/the-third-golden-age-of-software) — Grady Booch on AI as a new era of abstraction. (not read: fetch limit)
- [Mitchell Hashimoto's new way of writing code](https://newsletter.pragmaticengineer.com/p/mitchell-hashimoto) — How the HashiCorp founder now codes with agents. (not read: fetch limit)
- [Dax Raad's website](https://thdxr.com) — Dax's personal site. (not read: fetch limit)
- [Skin in the Game (Nassim Taleb)](https://www.amazon.com/Skin-Game-Hidden-Asymmetries-Daily/dp/042528462X) — Dax's book recommendation on asymmetric risk. (not read: fetch limit)
- [The Black Swan (Nassim Taleb)](https://www.amazon.com/Black-Swan-Improbable-Robustness-Fragility/dp/081297381X) — Second book recommendation, on rare high-impact events. (not read: fetch limit)

## Packages and tools

- [OpenCode](https://opencode.ai) — Open-source AI coding harness for the terminal and desktop that works with many model providers. · area: ai-llm
- [OpenCode Zen](https://opencode.ai/zen) — OpenCode's curated, paid model-access offering. · area: ai-llm
- [SST (Serverless Stack)](https://sst.dev) — Framework for deploying apps on AWS from code, built by the same team. · area: devops-infra
- [OpenNext](https://opennext.js.org) — Open-source adapter to run Next.js outside Vercel, for example on AWS. · area: devops-infra
- [tmux](https://github.com/tmux/tmux/wiki) — Terminal multiplexer in Dax's setup. · area: cli-terminal
- [Neovim](https://neovim.io) — Terminal editor in Dax's setup. · area: cli-terminal

## Worth learning next

- Add architecture guardrails (DDD boundaries, lint rules, patterns written down in an AGENTS.md) so coding agents in your Node.js services follow them.
- Schedule agent-driven refactor passes to pay down tech debt in a backend repo.
- Try OpenCode with a non-Anthropic model to compare harnesses.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/opencode
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e6a3657528d136)
