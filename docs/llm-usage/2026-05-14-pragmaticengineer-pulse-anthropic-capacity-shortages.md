---
title: "The Pulse: Did capacity shortages turn Anthropic hostile to devs?"
source: "The Pragmatic Engineer"
date: 2026-05-14
topic: llm-usage
tags: [claude-code, anthropic, rate-limits, ai-industry, ai-infrastructure]
link: "https://newsletter.pragmaticengineer.com/p/the-pulse-did-capacity-shortages-0e6"
gmail_thread: "19e274ddf684af7b"
---

## Summary

A free excerpt from The Pulse asking whether months of developer complaints about Claude Code (a "dumber" model, removed access on cheap plans, banned corporate accounts) were really Anthropic rationing scarce compute. The trigger is Anthropic renting xAI/SpaceX's whole Colossus 1 data centre and, at the same time, doubling Claude Code limits. The piece then reads the deal for what it says about Grok's weak market position and the Musk vs OpenAI feud, and lists what the following week's Pulse covered.

## Key takeaways

- With the new compute, Anthropic doubled Claude Code's 5-hour limits for Pro, Max, Team and seat-based Enterprise, dropped the peak-hour limit cut for Pro and Max, and raised API rate limits for Opus models.
- Anthropic says it planned for 10x growth but saw about 80x in revenue and usage, which makes capacity rationing a plausible explanation for perceived quality drops and access removals.
- Colossus 1 has over 220,000 Nvidia GPUs (H100, H200, GB200) and is roughly 45% of xAI's current capacity; leasing it suggests weak Grok demand, which barely showed up in the newsletter's February tooling survey.
- Practical lesson: when an AI tool's behaviour or limits change suddenly, provider capacity is a likely cause; don't build workflows that depend on a single vendor's plan limits.
- Next week's issue themes: forward deployed engineering demand at Google, OpenAI and Anthropic; layoffs at their highest since early 2023; Microsoft staff self-reporting "100% AI-generated code"; Bun rewritten in Rust with AI.

## Links

- [Anthropic's speed run to break people's goodwill](https://newsletter.pragmaticengineer.com/i/196004322/2-anthropics-speed-run-to-break-peoples-goodwill) — The earlier Pulse section on Claude Code "nerfs", account bans and the access experiment. (not read: fetch limit)
- [xAI: Anthropic compute partnership](https://x.ai/news/anthropic-compute-partnership) — xAI's announcement of leasing Colossus 1 to Anthropic, with the GPU counts quoted. (not read: fetch limit)
- [Claude Devs announcement on X](https://x.com/ClaudeDevs/status/2052064938840228237) — Anthropic's post on doubled Claude Code limits and higher Opus rate limits. (not read: failed)
- [xAI devs used Claude for coding and got cut off](https://newsletter.pragmaticengineer.com/i/184676515/xai-devs-used-claude-for-coding-and-got-cut-off) — January coverage of Anthropic cutting xAI off from Claude via Cursor. (not read: fetch limit)
- [Model distillation guide (Labelbox)](https://labelbox.com/guides/model-distillation/) — Explainer on training a smaller model from a larger model's outputs, the reason labs block rivals. (not read: fetch limit)
- [Post quoting Musk on Anthropic](https://x.com/FredLambert/status/2052166477818839416) — Source for Musk's earlier hostile remarks about Anthropic. (not read: failed)
- [Estimate of Colossus 1 share of xAI capacity](https://x.com/tanayj/status/2052078899744714908) — Post estimating Colossus 1 at ~45% of current and 20-25% of planned capacity. (not read: failed)
- [AI tooling survey: popular models](https://newsletter.pragmaticengineer.com/i/189777574/3-popular-models) — February survey section where Grok trailed open models like DeepSeek and Qwen. (not read: fetch limit)
- [What is OpenAI, really?](https://newsletter.pragmaticengineer.com/p/what-is-openai) — 2023 deep dive on OpenAI's nonprofit vs for-profit tensions. (not read: fetch limit)
- [The Pulse (full previous issue)](https://newsletter.pragmaticengineer.com/p/the-pulse-did-capacity-shortages) — The paid issue this excerpt came from. (not read: paywall)
- [The Pulse: forward deployed engineering](https://newsletter.pragmaticengineer.com/p/the-pulse-forward-deployed-engineering) — The following week's paid issue on FDE demand, layoffs and AI-code self-reporting. (not read: paywall)

## Packages and tools

- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's coding agent CLI; 5-hour usage limits doubled on paid plans. · area: ai-llm
- [Bun](https://github.com/oven-sh/bun) — JavaScript runtime, mentioned as rewritten in Rust with AI help. · area: runtime

## Worth learning next

- Build LLM features with provider fallback and rate-limit handling (retry budgets, multiple vendors behind one interface).
- What model distillation is and why API terms forbid using outputs to train rival models.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-pulse-did-capacity-shortages-0e6
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e274ddf684af7b)
