---
title: "Weekly Dose #31 - Mistral 5, Skydive, and what happens after the first demo"
source: "Machine Learning Pills"
date: 2026-12-18
topic: ai-engineering
tags: [ai-news, open-weight-models, coding-agents, agent-permissions, claude-api]
link: "https://mlpills.substack.com/p/weekly-dose-31-mistral-5-skydive"
gmail_thread: "1a28a4bc07bcce16"
---

## Summary

The AI news digest for 11 to 18 December 2026: Mistral 5 Nano and Flash open-weight models in preview, ChatGPT's Skydive computer-use mode on Mac, Codex making automatic approval review the desktop default, Meta's Muse Image 2 and Video 2 editing models, and an official Rust SDK for Claude in public beta. The theme is judging features on what happens after the first run: repeated edits, dropped streams, interrupting an agent halfway. The paid "HN Builder Signals" section is not in the email.

## Key takeaways

- Judge AI releases on things you can measure after the demo: cost per accepted result, time to intervene, which actions still need a person, what survives repeated edits, and what you can diagnose after a failure.
- Mistral 5 Nano (95B total, 7B active, fits one Hopper GPU) and Flash (422B, 24B active) are available as API and weights under Mistral's own licence; API prices are $0.105/$0.30 and $0.21/$0.60 per million input/output tokens. Measure cost per successful task, p95 latency and peak GPU memory on your own workload, since long contexts limit concurrency even on one GPU.
- Codex desktop now defaults to "Approve for me", where an AI reviewer checks eligible actions against your request and workspace policy; fewer prompts put more weight on the permission rules you set up front.
- Skydive cut OSWorld 2.1 task time from about eleven minutes to about two at similar accuracy, which also shortens the window to catch a wrong click; try it on reversible workflows first.
- Anthropic's Rust SDK (crate anthropic) has typed requests, streaming, structured outputs, retries and OpenTelemetry tracing, but minor releases may break before 1.0: pin it and test stream cancellation and retries.

## Links

- [Weekly Dose #31 - Mistral 5, Skydive, and what happens after the first demo](https://mlpills.substack.com/p/weekly-dose-31-mistral-5-skydive) — The digest itself; the email has no outbound content links, and its paid Hacker News section is not included.

## Packages and tools

- [Mistral 5 Nano and Flash](https://mistral.ai/) — Open-weight mixture-of-experts models in preview via API and downloadable weights. · area: ai-llm
- [Codex](https://openai.com/codex/) — OpenAI's coding agent; the desktop app now defaults to AI-reviewed automatic approvals. · area: ai-llm
- [anthropic (Rust crate)](https://crates.io/crates/anthropic) — Official Claude SDK for Rust in public beta, with streaming, retries and OpenTelemetry tracing. · area: ai-llm
- [LangGraph](https://github.com/langchain-ai/langgraph) — Agent graph framework used in the issue's recap project, a hotel concierge where a transport agent feeds a dining agent. · area: ai-llm

## Worth learning next

- Write integration tests that force a dropped LLM stream and a retry in your Node.js client and check the resulting traces.
- Define which agent actions in your workflows always need a human approval before turning on auto-approval.

## Source

- Issue on the web: https://mlpills.substack.com/p/weekly-dose-31-mistral-5-skydive
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a28a4bc07bcce16)
