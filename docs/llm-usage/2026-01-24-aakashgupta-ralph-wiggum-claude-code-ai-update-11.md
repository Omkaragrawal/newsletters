---
title: "Ralph Wiggum for Claude Code is Insane: AI Update #11"
source: "Product Growth (Aakash Gupta)"
date: 2026-01-24
topic: llm-usage
tags: [claude-code, coding-agents, agent-loop, context-engineering, ai-news]
link: "https://www.news.aakashg.com/p/ralph-wiggum"
gmail_thread: "19becee5b7e57cf9"
---

## Summary

Aakash Gupta's weekly AI update. The deep dive explains "Ralph", Geoffrey Huntley's technique of running a coding agent such as Claude Code in a plain bash loop, one fresh session per task, with state kept in git, a `prd.json` task list and a `progress.txt` learnings log. The news part reads OpenAI's simultaneous announcements ($20B+ annualised revenue, the $8 ChatGPT Go plan, ads on the free tier) as one coordinated lock-in play, then lists items such as GPT-5.2 Pro solving Erdős problem #281, Anthropic publishing Claude's constitution, xAI's gigawatt Colossus 2 cluster, and large funding rounds. It ends with podcast notes on Apollo's product-led growth and common AI startup pitfalls. A sponsor guide on agent KPIs is left out.

## Key takeaways

- Fight context rot by restarting, not compacting: each Ralph iteration starts a brand-new agent session with a clean context, so nothing is lost to lossy summaries; memory lives outside the model in git commits, `prd.json` (what's done and next) and `progress.txt` (learnings).
- The loop must sit outside the agent: a bash script (for example `cat prompt.md | claude -p` in a `for` loop with a max-iterations cap) decides when to stop, based on the task file or a completion marker in the output, never on the agent deciding it is "done". Running it as an in-session plugin brings back accumulating context.
- Size each task to fit one context window and give it binary acceptance criteria ("default value is 'medium'", not "looks good"), ordered by dependency; oversized tasks fail halfway and leave a mess.
- Feedback gates are what make it safe: the prompt requires `type-check` and tests to pass (and a browser check through Playwright's MCP server for UI work) before a task is committed and marked passed.
- Rough economics quoted: about $30 of API spend for 10 iterations on Sonnet (Opus costs about 5x per token), around $10.42 an hour in raw API cost by Huntley's estimate, with an hour of human cleanup on top.
- OpenAI's numbers: revenue roughly tripled each year ($2B, $6B, $20B+) on compute growing in step (0.2, 0.6, 1.9 GW), which the author reads as revenue being GPU-constrained; if you build on its platform, expect aggressive pricing and bundling.

## Links

### Big story and news

- [A business that scales with the value of intelligence](https://openai.com/index/a-business-that-scales-with-the-value-of-intelligence/) — OpenAI CFO Sarah Friar's post with the revenue and compute figures the issue quotes. (not read: fetch limit)
- ChatGPT Go launches worldwide — The $8/month tier with more messages, uploads and image generation on GPT-5.2 Instant, read by the author as a loss leader for lock-in. (not read: link not resolved)
- Demis Hassabis on no ads in Gemini — Interview where Google's DeepMind CEO says there are no plans for Gemini ads, which the author ties to protecting search ads. (not read: link not resolved)
- [Neel Somani's Erdős problem notes](https://www.ocf.berkeley.edu/~neel/erdos.html) — Account of using GPT-5.2 Pro on Erdős problem #281, which Terence Tao called perhaps the clearest case of AI solving an open problem. (not read: fetch limit)
- [Claude's new constitution](https://www.anthropic.com/news/claude-new-constitution) — Anthropic publishes the full document used in training to shape Claude's values and behaviour. (not read: fetch limit)
- Anna's Archive as the AI industry's shadow data broker — Report on the shadow library becoming a major source of training data. (not read: link not resolved)
- Thinking Machines co-founder joins OpenAI — How the turmoil at Mira Murati's lab ended. (not read: link not resolved)
- xAI Colossus 2 online — Described as the first gigawatt-scale AI training cluster. (not read: link not resolved)
- Claude connects to health data — New health-data integrations for Claude. (not read: link not resolved)
- Kling reaches $240M ARR — The video model's revenue after 18 months. (not read: link not resolved)
- xAI open-sources the new X algorithm — Release of the recommendation algorithm code. (not read: link not resolved)

### Resources

- 7 NotebookLM use cases — List of ways to use Google's NotebookLM. (not read: link not resolved)
- The shorthand guide to everything Claude Code — Condensed reference for Claude Code features. (not read: link not resolved)
- 10 metrics to measure and improve agent performance — Agent KPI list. (not read: link not resolved)

### Market

- Funding round-up — Humans& ($480M seed at $4.48B), Baseten ($300M Series E at $5B, pitching itself as "AWS for inference"), OpenEvidence ($250M at $12B, used by 40% of US physicians), Upscale AI ($200M for data-centre networking), Deepgram ($130M for real-time voice) and OpenAI seeking $50B at $750-830B. (not read: link not resolved)

### Deep dive: Ralph

- $297 of API spend versus a $50,000 outsourcing quote — The anecdote that opens the deep dive. (not read: link not resolved)
- [snarktank/ralph](https://github.com/snarktank/ralph) — Open-source implementation of the Ralph loop with prompt, PRD and progress files. (not read: fetch limit)
- [ghuntley/how-to-ralph-wiggum](https://github.com/ghuntley/how-to-ralph-wiggum) — Geoffrey Huntley's guide to the technique he invented. (not read: fetch limit)
- [Claude Code ralph-wiggum plugin](https://github.com/anthropics/claude-code/tree/main/plugins/ralph-wiggum) — The in-session plugin version, which the author argues defeats the purpose because context still accumulates. (not read: fetch limit)

### Podcast

- Convergence podcast: what's killing AI startups and Apollo's PLG playbook — Chase usage before revenue, PLG only works for a daily pain, and startups fail by chasing benchmarks and every model release, demo-only magic and raising too much too early. (not read: link not resolved)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent, run headless with `-p` inside the Ralph loop. · area: ai-llm
- [ralph](https://github.com/snarktank/ralph) — Bash-loop harness that runs a coding agent one task per fresh session until a PRD is complete. · area: ai-llm
- [Playwright MCP](https://github.com/microsoft/playwright-mcp) — MCP server that lets an agent drive a browser to verify UI work. · area: testing
- [Prisma](https://www.npmjs.com/package/prisma) — TypeScript ORM used in the example iteration log for the schema migration. · area: databases-orms
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager whose `type-check` and `test` scripts act as the loop's quality gate. · area: build-tooling
- [NotebookLM](https://notebooklm.google.com/) — Google's source-grounded research notebook. · area: ai-llm
- [Blink](https://blink.new/) — Full-stack agentic app builder. · area: ai-llm

## Worth learning next

- Writing a Ralph-style loop for a Node.js service: a task file with binary acceptance criteria, `npm test` and `tsc --noEmit` as gates, and one commit per task.
- Context rot and compaction: why long agent sessions degrade and when a fresh session beats a summary.
- Headless agent runs in CI (Claude Code `-p`) and the permission and sandboxing choices that makes safe.

## Source

- Issue on the web: https://www.news.aakashg.com/p/ralph-wiggum
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19becee5b7e57cf9)
