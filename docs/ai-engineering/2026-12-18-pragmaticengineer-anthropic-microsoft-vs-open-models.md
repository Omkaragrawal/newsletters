---
title: "The Pulse: Anthropic & Microsoft teaming up to stop capable open models?"
source: "The Pragmatic Engineer"
date: 2026-12-18
topic: ai-engineering
tags: [open-models, llm-cost, ai-policy, ai-spend]
link: "https://newsletter.pragmaticengineer.com/p/the-pulse-anthropic-and-microsoft-3ae"
gmail_thread: "1a2854acdcdd63e0"
---

## Summary

A free excerpt from The Pulse on how open models (mostly Chinese) are taking a fast-growing share of AI spend, and how closed-model labs are responding through regulation. It covers the cost data behind the shift, Anthropic's and Microsoft's public calls for model-release controls and "know your customer" rules, and the US TRACE bill that would require hosting platforms like Hugging Face and GitHub to verify anyone uploading or downloading covered models. The author reads this as an attempt at regulatory capture and lists who would be hurt.

## Key takeaways

- Open models are now a real cost lever: Vercel's data shows open-model spend rose from 3% to 31% of AI spend on its platform in about six months, Pinterest reported a 90% cost cut and Uber large savings by moving token-heavy but less critical work to open models.
- Treat model choice as a portability risk: if TRACE-style KYC rules pass, access to open weights through US platforms (Hugging Face, GitHub) and US inference providers could get much harder, so keep your LLM layer provider-agnostic.
- TRACE targets "foreign adversary models" and models above a size or capability threshold, with fines up to $50,000 for platforms that don't verify users.
- Those hurt would include inference providers (Fireworks AI, Modal, Baseten), routers like OpenRouter and coding harnesses built on open models (OpenCode, Factory).
- The rest of that week's Pulse covered a 24-hour Outlook outage, a six-day Terraform Cloud outage at IBM/HashiCorp and Proton's switch from banning to mandating AI (paid).

## Links

- [The Pulse (full issue this excerpt is from)](https://newsletter.pragmaticengineer.com/p/the-pulse-anthropic-and-microsoft) — The paid issue with all four topics. (not read: from issue text)
- [OpenAI and Anthropic vs Chinese AI model competition (WSJ)](https://www.wsj.com/tech/ai/openai-anthropic-china-ai-model-competition-7ae7665b) — Reporting on the competitive pressure Chinese open models put on the closed labs. (not read: from issue text)
- [The Pulse: a trend of trying to cut AI spend](https://newsletter.pragmaticengineer.com/p/the-pulse-a-trend-of-trying-to-cut-328) — Earlier coverage of companies moving to open models to reduce AI bills. (not read: from issue text)
- [The Pulse: tech companies move to open models](https://newsletter.pragmaticengineer.com/p/the-pulse-tech-companies-move-to) — Earlier coverage of large workloads shifting to open models, including Uber's savings. (not read: from issue text)
- [The state of production AI in 2026 (Vercel)](https://vercel.com/blog/the-state-of-production-ai-in-2026) — Vercel's platform data on open vs closed model spend. (not read: from issue text)
- [Dario Amodei on draft AI legislation (X)](https://x.com/DarioAmodei/status/2129813875638100084) — Anthropic's CEO saying he has been reading draft bills and advocating for strong guardrails. (not read: from issue text)
- [Dario Amodei on model-release blocking and risk reports (X)](https://x.com/DarioAmodei/status/2130409054237298715) — Post agreeing with bills that can block model releases and require public redacted risk reports. (not read: from issue text)
- [TRACE bill text (PDF)](https://www.cotton.senate.gov/wp-content/uploads/2026/12/12.10.26-Open-AI-Bill.pdf) — The bipartisan bill requiring identity checks for uploading or downloading covered AI models. (not read: from issue text)
- [Tim Sweeney on the TRACE bill (X)](https://x.com/TimSweeneyEpic/status/2130655415167770918) — Epic's CEO arguing the bill is regulatory capture and that open processes are better for finding flaws. (not read: from issue text)
- [The Pulse: why did Outlook email go down?](https://newsletter.pragmaticengineer.com/p/the-pulse-why-did-outlook-email-go) — This week's issue: Outlook's 24-hour outage, more on open-model regulation, the Terraform Cloud outage and Proton's AI mandate. (not read: from issue text)

## Packages and tools

- [OpenRouter](https://openrouter.ai/) — Model router whose token-usage data shows the open-model crossover. · area: ai-llm
- [Hugging Face](https://huggingface.co/) — Model hosting hub that TRACE would require to verify users. · area: ai-llm
- [OpenCode](https://opencode.ai/) — Open coding agent harness that relies heavily on open models. · area: ai-llm

## Worth learning next

- Put an abstraction over LLM providers in a Node.js backend (one interface, routing by task cost), so cheaper open models can take token-heavy work.
- Self-hosting or using inference providers for open models (vLLM, quantised weights) and comparing cost per task with evals.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-pulse-anthropic-and-microsoft-3ae
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2854acdcdd63e0)
