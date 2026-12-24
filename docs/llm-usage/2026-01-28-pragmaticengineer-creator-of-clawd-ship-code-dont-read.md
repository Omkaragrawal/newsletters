---
title: "The creator of Clawd: \"I ship code I don't read\""
source: "The Pragmatic Engineer"
date: 2026-01-28
topic: llm-usage
tags: [coding-agents, ai-coding-agents, developer-workflow, personal-agents, codex, claude-code]
link: "https://newsletter.pragmaticengineer.com/p/the-creator-of-clawd-i-ship-code"
gmail_thread: "19c05e33ad167832"
---

## Summary

Gergely Orosz interviews Peter Steinberger, founder of PSPDFKit and creator of Clawdbot (renamed Moltbot the day before, later OpenClaw), who made more than 6,600 commits alone in January by running AI agents as his whole team. The episode notes list ten lessons from how he works: closing the loop so agents verify their own output, treating pull requests as "prompt requests", replacing code review with architecture discussions, running 5 to 10 agents in parallel, long up-front planning with Codex, local instead of remote CI, and caring about outcomes over implementation. Gergely's read is that this is still software engineering: Peter keeps the architecture in his head and polices extensibility and style as the project's "benevolent dictator", in an experimental project where moving fast is the point.

## Key takeaways

- Close the loop: design projects so the agent can compile, lint, run and check its own output (Peter starts projects as CLIs for this reason); an agent that can't verify its work needs a human to do it.
- Plan long, then let it run: he iterates on a plan with the agent, pushes back until it is solid, then kicks it off and moves to the next task. He prefers Codex for long unattended runs because Claude Code stops more often to ask clarifying questions.
- Treat incoming PRs as "prompt requests": the prompt that produced a change is more useful than the diff, and external contributions are often re-implemented from the idea rather than merged.
- Run tests locally through the agents instead of waiting about 10 minutes for remote CI on every change.
- Spend attention on system design, not on code that just reshapes data, which he argues is most application code; deliberately under-prompting sometimes surfaces solutions you didn't think of.
- Running a 70-person company taught him to let go of code that isn't exactly how he would write it, a habit that transfers directly to working with agents.
- Context matters: this is a fast-moving hobby project, not a regulated production system, so copy the loop-closing and planning habits before the "no code review" ones.

## Links

### Peter Steinberger's writing and projects

- [Shipping at Inference-Speed](https://steipete.me/posts/2025/shipping-at-inference-speed) — Peter describes coding mostly through GPT-5.2 Codex, rarely reading the generated code, focusing on languages, dependencies and system design across several parallel projects, committing straight to main, keeping docs folders for agents, and starting projects as CLIs so agents can check their output.
- [Vibe Meter: Monitor Your AI Costs](https://steipete.me/posts/2025/vibe-meter-monitor-your-ai-costs) — Post about a small app he built to track spending on AI tools. (not read: fetch limit)
- [Moltbot](https://www.molt.bot/) — Home page of the open-source personal AI assistant that lives in messaging apps (formerly Clawdbot at clawd.bot). (not read: fetch limit)
- [Hiring a distributed team (Nutrient blog)](https://www.nutrient.io/blog/hiring-a-distributed-team) — PSPDFKit's write-up on building a remote team, mentioned in the PSPDFKit part of the episode. (not read: fetch limit)
- [PSPDFKit company history (Nutrient)](https://www.nutrient.io/company/about/pspdfkit) — Background on the PDF SDK company Peter founded in 2011, now Nutrient. (not read: fetch limit)

### Related Pragmatic Engineer deep dives

- [When AI writes almost all code, what happens to software engineering?](https://newsletter.pragmaticengineer.com/p/when-ai-writes-almost-all-code-what) — Gergely's piece on how the role changes once agents write most code. (not read: fetch limit)
- [Software engineering with LLMs in 2025: reality check](https://newsletter.pragmaticengineer.com/p/software-engineering-with-llms-in-2025) — Survey of how teams were really using LLM tools in 2025 versus the hype. (not read: fetch limit)
- [TDD, AI agents and coding with Kent Beck](https://newsletter.pragmaticengineer.com/p/tdd-ai-agents-and-coding-with-kent) — Kent Beck on test-driven development as a way to keep coding agents honest. (not read: fetch limit)
- [AI tools for software engineers, but without the hype – with Simon Willison](https://newsletter.pragmaticengineer.com/p/ai-tools-for-software-engineers-simon-willison) — Simon Willison's practical take on using LLM tools as an engineer. (not read: fetch limit)

### Tools and models mentioned

- [Ralph Wiggum plugin for Claude Code](https://github.com/anthropics/claude-code/tree/main/plugins/ralph-wiggum) — Official Claude Code plugin that keeps an agent looping on a task until it is done. (not read: failed)
- [Claude Opus 4.5 announcement](https://www.anthropic.com/news/claude-opus-4-5) — Anthropic's release post for the model discussed in the episode. (not read: fetch limit)
- [Gemini 2.5 Pro docs](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/gemini/2-5-pro) — Vertex AI model page for Gemini 2.5 Pro. (not read: fetch limit)

## Packages and tools

- [Moltbot / OpenClaw](https://www.molt.bot/) — Open-source personal AI agent you message from chat apps; can read mail, edit docs, push code and run tasks on your machine. · area: ai-llm
- [MCPorter](https://github.com/steipete/mcporter) — Peter Steinberger's tool for calling and packaging MCP servers from code and the command line. · area: ai-llm
- [Codex](https://openai.com/codex) — OpenAI's coding agent, Peter's main tool for long-running tasks. · area: ai-llm
- [Claude Code](https://code.claude.com) — Anthropic's terminal coding agent. · area: ai-llm
- [Cursor](https://cursor.com) — AI code editor. · area: ai-llm
- [Antigravity](https://antigravity.google) — Google's agent-first coding environment. · area: ai-llm

## Worth learning next

- Making a Node.js repo "agent-verifiable": one command that builds, lints, type-checks and runs tests locally, so an agent can close the loop without CI.
- Writing implementation plans with an agent before execution, and keeping agent-readable docs (AGENTS.md, a docs folder) in the repo.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-creator-of-clawd-i-ship-code
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c05e33ad167832)
