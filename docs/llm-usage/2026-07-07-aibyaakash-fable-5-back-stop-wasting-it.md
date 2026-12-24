---
title: "Fable 5 is back. Stop Wasting It on Tasks Sonnet Can Do"
source: "AI by Aakash"
date: 2026-07-07
topic: llm-usage
tags: [claude-code, llm-models, model-routing, prompting, agent-memory, coding-agents]
link: "https://www.aibyaakash.com/p/fable-5"
gmail_thread: "19f395ef7e6cd4e1"
---

## Summary

A news round-up plus a deep dive on using Claude Fable 5 after its 18-day export-control suspension ended. The news covers Fable 5's return (with a new safety filter that reroutes some requests to Opus 4.8 and a US government pre-release access deal), Claude Science, Claude Sonnet 5 becoming the free-tier default, Microsoft's Frontier Company and a few eval and memory resources. The deep dive is a playbook: route only weeks-long jobs to Fable 5, use a full-context kickoff template, five prompt patterns, `/goal` and `/loop` runs with a planning/execution/verification "barbell", and a local memory folder.

## Key takeaways

- Routing rule: work that would take weeks by hand goes to the frontier model; work that takes minutes goes to Sonnet. Put the rule in CLAUDE.md so the choice isn't made by mood, and don't burn the expensive model on chat-style questions.
- For big migrations, give the whole job up front (goal, in/out of scope, constraints, definition of done) and require "plan first, list the files, wait for go-ahead, then execute in one pass".
- Long runs take minutes per response and hours per job, so raise API timeouts before anything else; a timeout tuned for a 10-second reply kills the run mid-plan.
- Prompt patterns that mattered: make the agent audit every progress claim against a tool result from the session, separate "observe and report" from "act" in unattended pipelines, give the why behind a request, choose effort level on purpose, and rewrite old step-by-step skills as outcome descriptions.
- Barbell cost strategy for loops: frontier model for the first ~10% (planning, spec) and last ~10% (verification against the spec), cheap Sonnet/Haiku subagents for the 80% of execution in between.
- A persistent local memory folder (project map, SOPs, decision log, a self-updating memory file with one lesson per note) reportedly helped Fable 5 on long-horizon tasks about three times more than it helped Opus 4.8.
- Watch for silent quality drops: the new classifier can reroute benign security-adjacent coding or "narrate your reasoning" prompts to Opus 4.8; Fable 5 also has 30-day data retention, so think before sending sensitive data.
- Sonnet 5 scores 63.2% on agentic coding versus Opus 4.8's 69.2% at $2 per million input tokens and is now the free default; any moat built on access to expensive intelligence keeps resetting.

## Links

### News

- [Anthropic is bringing back Claude Fable 5 globally after US lifts export control order](https://venturebeat.com/2026/07/01/anthropic-is-bringing-back-claude-fable-5-globally-after-us-lifts-export-control-order-where-can-enterprises-access-it/) — Coverage of Fable 5's return across Claude plans, capped at half of weekly limits until July 7, with a stricter cyber filter and US pre-release access to future models. (not read: fetch limit)
- [Claude Science: an AI workbench for scientists](https://www.anthropic.com/news/claude-science-ai-workbench) — Research app with 60+ connectable scientific databases, citation checking and compute that runs on the lab's own machine, aimed at teams blocked by patient-data rules; Anthropic also offers fifty $30,000 grants. (not read: fetch limit)
- [Introducing Claude Sonnet 5](https://www.anthropic.com/news/claude-sonnet-5) — Anthropic's most agentic Sonnet, close to Opus 4.8 on agentic coding at a much lower price and now the free-tier default. (not read: fetch limit)
- [Microsoft launches Frontier Company with $2.5B for AI deployment](https://thenextweb.com/news/microsoft-frontier-company-2-5-billion-ai-deployment) — A new unit placing about 6,000 engineers and sector specialists at client sites to build and run AI systems; consulting as the distribution channel for enterprise AI. (not read: fetch limit)

### Resources

- [From vibe checks to data-driven agent evaluation](https://codelabs.developers.google.com/codelabs/production-ready-ai-roadshow/2-evaluating-multi-agent-systems/evaluating-multi-agent-systems) — Google codelab on replacing manual testing of a multi-agent system with model-based grading, handling non-deterministic outputs and wiring evals into CI/CD on Cloud Run. (not read: fetch limit)
- [Are We Ready For An Agent-Native Memory System?](https://arxiv.org/abs/2606.24775) — Paper arguing agent-memory benchmarks treat memory as a black box and ignore backend data-management trade-offs and cost; no single memory architecture fits every workload. (not read: fetch limit)
- [Introducing Claude Tag](https://www.anthropic.com/news/introducing-claude-tag) — Tag @Claude in Slack like a teammate and have it work in the cloud and report back; the issue's setup guide recommends switching the default model to Sonnet and checking token spend and memory files in the admin panel after the first run. (not read: fetch limit)

### Deep dive

- [Stripe and Claude: customer story](https://claude.com/customers/stripe) — Stripe used Fable 5 on a 50-million-line Ruby migration, compressing about two months of estimated team effort into one day. (not read: fetch limit)

## Packages and tools

- [Claude Fable 5](https://www.anthropic.com/claude) — Anthropic's top model, back after an 18-day suspension; meant for multi-day autonomous jobs and large migrations. · area: ai-llm
- [Claude Sonnet 5](https://www.anthropic.com/news/claude-sonnet-5) — Cheaper agentic model, now the default for everyday work. · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Coding agent; `/goal` runs a task until done, `/loop` runs on an interval, "ultrathink" asks for max reasoning for one turn. · area: ai-llm
- [Claude Tag](https://www.anthropic.com/news/introducing-claude-tag) — @Claude in Slack that works in the cloud and reports back. · area: ai-llm
- [NotebookLM](https://notebooklm.google.com/) — Google's notebook tool, now with 60-second Short Video Overviews. · area: ai-llm
- [Cursor](https://cursor.com/) — AI code editor, now with an iOS app to start agents and review diffs from a phone. · area: ai-llm

## Worth learning next

- Write a model-routing section and a big-job kickoff template into the CLAUDE.md of a Node.js repo, then try it on a real dependency migration.
- Set up a small agent memory folder (decision log plus one-lesson-per-file notes) and compare long sessions with and without it.

## Source

- Issue on the web: https://www.aibyaakash.com/p/fable-5
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f395ef7e6cd4e1)
