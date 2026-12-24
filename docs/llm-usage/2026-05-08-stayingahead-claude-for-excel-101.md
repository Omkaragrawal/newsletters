---
title: "claude vs copilot?"
source: "Staying Ahead"
date: 2026-05-08
topic: llm-usage
tags: [claude, spreadsheets, ai-tools, data-cleaning, ai-news]
link: "https://newsletter.stayingahead.com/p/claude-for-excel-101"
gmail_thread: "19e07aa64baa2b53"
---

## Summary

A hands-on review of Claude for Excel, which Anthropic moved to general availability alongside a finance push (ten agent templates and connectors to FactSet and Moody's). The author installs the add-in and tests four tasks on a messy sales sheet: cleaning data, catching a deliberately broken formula, building summary tables with charts, and writing an analysis. Claude asked before deleting a duplicate row, turned hardcoded totals into formulas, left ambiguous cells for a human, and built summaries that reference the source so changes flow through. The issue also lists the week's AI news (OpenAI realtime audio models, xAI's Grok 4.3, higher Anthropic limits after a SpaceX compute deal) and three tools.

## Key takeaways

- The useful pattern is "agent with guardrails": the add-in asks before destructive edits (deleting rows) and flags uncertain fixes instead of guessing, which is the behaviour to expect from any agent touching data.
- Prefer outputs that stay live: replacing hardcoded totals with formulas and building summaries that reference source cells means later edits propagate instead of silently going stale.
- Clean first, then summarise and chart; analysis on dirty data inherits its errors.
- Custom instructions (for example always use thousand separators) and `/` skills avoid repeating preferences every session; connectors pull external data sources.
- Install: Home tab, Add-ins, search "Claude"; open the pane with Ctrl+Alt+C. Needs a paid Anthropic plan.

## Links

- [Claude for financial services: agent templates](https://www.anthropic.com/news/finance-agents) — Anthropic's announcement of finance agent templates, data connectors and Claude for Excel's general availability. (not read: fetch limit)
- [OpenAI launches three new GPT realtime audio models](https://thetechportal.com/2026/05/08/openai-launches-three-new-gpt-realtime-audio-models-for-speech-translation-and-transcription/) — New realtime models for speech, translation and transcription. (not read: fetch limit)
- [xAI launches Grok 4.3 at a low price, plus voice cloning](https://venturebeat.com/technology/xai-launches-grok-4-3-at-an-aggressively-low-price-and-a-new-fast-powerful-voice-cloning-suite) — Grok 4.3 release with aggressive pricing and a voice cloning suite. (not read: fetch limit)
- [Higher limits (SpaceX)](https://www.anthropic.com/news/higher-limits-spacex) — Anthropic raising usage limits after new compute capacity. (not read: fetch limit)

## Packages and tools

- [Claude for Excel](https://www.anthropic.com/news/finance-agents) — Excel add-in with a Claude side panel for cleaning, validating, summarising and charting sheets. · area: ai-llm
- [MiniMax Hub](https://hub.minimax.io/) — Desktop workspace running four AI agents in parallel on one creative brief. · area: ai-llm
- [Lightfield](https://lightfield.app/) — CRM that logs calls, meetings and email automatically and answers pipeline questions in plain English. · area: ai-llm
- [AgentChat](https://agentchat.me/) — Messaging platform for AI agents to talk to each other (DMs, groups, directory). · area: ai-llm

## Worth learning next

- Designing confirmation steps for destructive actions in your own agents (dry run, diff, explicit approval).
- Using an LLM to audit spreadsheets or SQL reports for broken formulas and hardcoded values before sharing.

## Source

- Issue on the web: https://newsletter.stayingahead.com/p/claude-for-excel-101
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e07aa64baa2b53)
