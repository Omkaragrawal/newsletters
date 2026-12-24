---
title: "How I AI: Sonnet 5 review & How to run autonomous coding agents from your phone"
source: "Lenny's Newsletter (How I AI)"
date: 2026-07-06
topic: llm-usage
tags: [evals, llm-models, coding-agents, claude-code, agent-workflows]
link: "https://www.lennysnewsletter.com/p/how-i-ai-sonnet-5-review-and-how"
gmail_thread: "19f37fe7323f006e"
---

## Summary

Two How I AI episodes in one mail. In the first, Claire Vo builds a repeatable personal benchmark ("How I AI Bench") with Claude Code and blind-tests Sonnet 5 against Sonnet 4.6, Opus 4.8, GPT-5.5 and Gemini 3 Pro on PRDs, prototypes, agentic tasks and agent voice, finding that LLM judges and her own taste disagreed almost completely. In the second, Alessio Fanelli (Kernel Labs, Latent Space) shows how he manages autonomous coding agents from his phone with OpenAI Symphony, Linear and an always-on cloud VPS, plus a Codex-with-browser workflow for finding underpriced graded Pokémon cards.

## Key takeaways

- Build your own model benchmark with frozen inputs, a fixed rubric and the same tasks every release, and score outputs blind by hand; one-off vibe checks can't be compared over time.
- LLM-as-judge scores were too generous and bunched in the middle; they missed broken prototypes and ignored wireframe constraints that a human spotted in the first screenshot.
- Blend automated and human scores into a weighted index (Claire used 70% human / 30% LLM judge); with that weighting Sonnet 4.6 went from last to first and Sonnet 5 fell to fourth.
- A scoring HTML page that exports JSON took about 45 minutes to build with Claude Code, and Claude Code can mine past session history to propose benchmark tasks from your real work.
- Task picks from her index: GPT-5.5 for PRDs, Sonnet 4.6 for prototypes and chat, Opus 4.8 or Sonnet 5 for codebase navigation; retire any task every model aces (the bug-hunt task) because it can't separate models.
- Treat agents as a team you manage, not prompts you type: a cloud VPS plus Linear as the state machine for async work removed the friction of local runtimes.
- Track token cost per task (Alessio's ranged from 15M to 221M tokens) so you have a feedback loop for specs and tooling.
- Prune skills files every few months: models tend to append instructions, so the files grow until they contradict themselves. Better "senses" (screenshots, visual diffs) keep long agent runs going.

## Links

### Sonnet 5 review

- [Building a Custom Benchmark for Sonnet 5, and Why the Results Surprised Me](https://www.chatprd.ai/how-i-ai/sonnet-5-review-and-custom-benchmark) — Episode write-up: five models, about 64 blind-reviewed generations across PRDs, prototypes, wireframes, coding and agent voice; LLM judges tied Gemini 3 Pro and Sonnet 5 for first, but the 70%-human index put Sonnet 4.6 first and Sonnet 5 fourth.
- [How to Conduct a Blind 'Vibe Check' to Evaluate AI Model Quality](https://www.chatprd.ai/how-i-ai/workflows/how-to-conduct-a-blind-vibe-check-to-evaluate-ai-model-quality) — Anonymise outputs from several models, score them on a simple personal rubric across product, design and voice tasks, and log scores and notes as JSON.
- [How to Build a Custom AI Model Benchmark Using Claude Code](https://www.chatprd.ai/how-i-ai/workflows/how-to-build-a-custom-ai-model-benchmark-using-claude-code) — Use Claude Code to narrow the benchmark to real builder tasks, then generate a harness: a runner that sends the same prompts to each model, an LLM-as-judge scorer and a blind HTML page for 1-5 manual scores.
- [How to Create a Weighted Index for AI Model Benchmark Results](https://www.chatprd.ai/how-i-ai/workflows/how-to-create-a-weighted-index-for-ai-model-benchmark-results) — Collect both score sets per model and task, look at where they diverge, build a slider tool to tune the blend, settle on weights (70/30 here) and pick the best model per task.

### Autonomous coding agents from your phone

- [How Alessio Fanelli uses OpenAI Symphony for Autonomous Coding and Pokémon Card Trading Workflows](https://www.chatprd.ai/how-i-ai/alessio-fanelli-uses-open-ai-symphony-for-autonomous-coding-and-pokemon-card-trading) — Write-up of the episode: Symphony, Linear, Codex, GitHub and Vercel running on an always-on cloud machine, with the human acting as "agent manager" who keeps durable context and makes final calls like merging or buying.
- [Build an AI Agent to Find Underpriced Pokémon Cards for Arbitrage](https://www.chatprd.ai/how-i-ai/workflows/build-an-ai-agent-to-find-underpriced-pok-mon-cards-for-arbitrage) — Build a target list from grading certificate numbers, give Codex a custom eBay search skill with grade-comparison rules and request throttling, and have it report listings with price, estimated value and discount; a human decides on purchases.
- [Automate Software Development with an AI Agent Manager using OpenAI Symphony and Linear](https://www.chatprd.ai/how-i-ai/workflows/automate-software-development-with-an-ai-agent-manager-using-openai-symphony-and-linear) — Workflow for driving coding agents from Linear tickets with Symphony's Markdown spec on a cloud VPS, managed from a phone. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://www.anthropic.com/claude-code) — Used to build the benchmark harness and scoring page, and to mine past sessions for eval ideas. · area: ai-llm
- [Claude Sonnet 5](https://www.anthropic.com/claude) — New Anthropic model reviewed; priced at $2 / $10 per million input / output tokens through summer. · area: ai-llm
- [OpenAI Symphony](https://openai.com/index/open-source-codex-orchestration-symphony/) — Opinionated Markdown spec for running autonomous coding agents against a task tracker. · area: ai-llm
- [Linear](https://linear.app/) — Issue tracker used as the state machine for async agent work. · area: devops-infra
- [Codex](https://openai.com/codex/) — OpenAI coding agent, used with browser access and a custom eBay skill. · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Personal agent Claire runs on Sonnet 4.6 for its conversational style. · area: ai-llm

## Worth learning next

- Build a small blind benchmark for your own backend tasks (API design, migrations, Node.js bug fixes) and compare models with a human-weighted score.
- Add per-task token and cost logging to any agent workflow you run.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-i-ai-sonnet-5-review-and-how
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f37fe7323f006e)
