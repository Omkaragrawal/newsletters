---
title: "Weekly Dose #32 - Claude Gets Smarter, GLM Goes Open-Weight and Codex Finds Its Voice"
source: "Machine Learning Pills"
date: 2026-12-26
topic: ai-engineering
tags: [ai-news, claude-api, open-weight-models, llm-cost, agent-costs]
link: "https://mlpills.substack.com/p/weekly-dose-32-claude-gets-smarter"
gmail_thread: "1a2b29626d696a55"
---

## Summary

The weekly builder-focused AI news roundup for 19 to 26 December 2026, five items with a "why it matters" and a practical step for each: Claude Opus 5.6 and Sonnet 5.6 reject requests that turn thinking off, Anthropic's Resumable Messages beta for finishing a cut-off block, Z.ai's open GLM-5.4 weights and licence terms, OpenAI's limited GPT-Ada access through its Voyager programme, and a sound-generation feature in Codex and ChatGPT. The common thread is that per-token price can stay flat while the cost to finish a job changes, and the closing take argues for measuring cost per successful job.

## Key takeaways

- Measure cost per success, not per call: an agent that costs $15 for 100 jobs and finishes 90 (about 17 cents per success) beats one that costs $10 and finishes 50 (20 cents). Log a job ID that survives retries, total spend including failed attempts, an independent pass check, and human fix-up time.
- Claude Opus 5.6 and Sonnet 5.6 keep thinking on, so a shared client that explicitly disables thinking gets an API error after a model-ID switch; replay real production requests unchanged against the new model before migrating. Prices stayed flat (Sonnet $2/$10, Opus $4/$20 per million input/output tokens); self-serve Opus 5.6 defaults to 30-day retention, with zero retention by application.
- Resumable Messages (beta) lets you send back completed blocks plus a resumption token so the API replays only the unfinished block, such as half a tool-call JSON; each resume is billed and the earlier output counts again as input. Test a forced mid-call cutoff and check the completed tool runs exactly once.
- GLM-5.4 open weights run the same 28 layers twice, so you store them once but pay compute for both passes: fitting in memory says little about concurrent capacity. The custom licence requires a security review before commercial use for some providers with over $1B group revenue. Price a real week of traffic, idle hours included, before buying GPUs.
- Generating more candidates only pays off with a cheap, reliable check (Diode runs extra circuit-board layouts through simulation and manufacturing checks); compare one attempt against three under a fixed budget.
- The rewind: parallelising two quote lookups cut a step from 320 ms to 200 ms, but with 800 ms of model time the user saw only an 11% improvement.

## Links

- [Weekly Dose #32](https://mlpills.substack.com/p/weekly-dose-32-claude-gets-smarter) — The issue itself; the email's item links and podcast links are redirect-only and some bonus content is for paid subscribers. (not read: from issue text)

## Packages and tools

- [Claude API](https://docs.anthropic.com/) — Opus 5.6 and Sonnet 5.6 always think; Resumable Messages beta resumes an unfinished block. · area: ai-llm
- [GLM-5.4](https://huggingface.co/zai-org) — Z.ai's open-weight model, published on Hugging Face under a custom licence. · area: ai-llm
- [OpenAI Codex](https://openai.com/codex/) — Coding agent that can now generate sound effects from text with timing instructions. · area: ai-llm

## Worth learning next

- Add per-job cost accounting (spend across retries, pass/fail, human fix time) to an agent pipeline.
- Self-hosting break-even maths: throughput per GPU, idle time and peak latency versus API pricing.

## Source

- Issue on the web: https://mlpills.substack.com/p/weekly-dose-32-claude-gets-smarter
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2b29626d696a55)
