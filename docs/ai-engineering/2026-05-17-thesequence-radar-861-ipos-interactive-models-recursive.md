---
title: "The Sequence Radar #861: Last Week in AI: IPOs, Interactive Models, and Recursive Dreams"
source: "TheSequence"
date: 2026-05-17
topic: ai-engineering
tags: [ai-news, agent-memory, ai-research, ai-industry, ai-hardware]
link: "https://thesequence.substack.com/p/the-sequence-radar-861-last-week"
gmail_thread: "19e35a0a7df5939a"
---

## Summary

TheSequence's weekly radar frames the week around agency: who shapes and improves intelligence. The editorial reads Cerebras's IPO as proof the AI race is still physical (chips, power, capital), Thinking Machines' interaction models as a bet on AI that stays present in real time instead of disappearing to run tasks, and the "AI scientist" launches (Recursive Superintelligence, Adaption's AutoScientist) as recursive self-improvement turning into a venture category. Research covers multimodal agent memory, self-tuning memory retrieval, a Kubernetes-native sandbox layer for agent training, agentic time-series forecasting and a small encoder-based safety guard. Ten funding, legal and earnings items close the issue.

## Key takeaways

- Agent memory has a real trade-off: text memory drops fine visual detail while image memory keeps it but loses track of which state is current; the best method on MemEye scores only about 0.49.
- Letting an LLM read per-question failure logs and retune the retrieval config (fusion mode, weights, context budget) lifted LoCoMo F1 from 30.5% to 54.3% in EVOLVEMEM, with guards that revert regressions.
- Decoupling the sandbox/environment service from the agent harness and trainer (Orchard Env on Kubernetes) makes agent training data and recipes reusable; its 30B SWE recipe hits 67.5% on SWE-bench Verified.
- A 0.3B non-autoregressive encoder (GLiGuard) can classify prompt/response safety, 14 harm categories and 11 jailbreak types in one pass, matching 7B-27B guard models at up to 16x throughput: a cheap moderation layer option.
- Thinking Machines' interaction models stream audio/video/text in 200ms micro-turns with a background model for long reasoning and tools; turn-taking latency reported at 0.40s vs 1.18s for GPT-realtime (self-reported).

## Links

### AI research

- [MemEye: visual-centric evaluation for multimodal agent memory](https://arxiv.org/html/2605.15128v1) — A 371-question benchmark across eight life scenarios that scores how fine-grained the visual evidence is and how deep the memory reasoning must go; 13 memory methods on four VLMs top out near 0.49, with text memory losing details and image memory struggling with which state is still valid.
- [EVOLVEMEM: self-evolving memory architecture via AutoResearch](https://arxiv.org/html/2605.13941v1) — An agent memory system whose retrieval settings are rewritten by an LLM diagnosis module reading failure logs, with revert and explore safeguards; LoCoMo F1 rises from 30.5% to 54.3% with GPT-4o and evolved configs transfer across benchmarks.
- [Orchard: an open-source agentic modeling framework](https://arxiv.org/html/2605.15040v1) — Builds on a thin Kubernetes-native sandbox service independent of harness, trainer and domain; recipes reach 67.5% on SWE-bench Verified (30B), 68.4% on web benchmarks (4B) and 59.6% pass@3 on Claw-Eval.
- [NEXUS: an agentic framework for time series forecasting](https://arxiv.org/html/2605.14389v1) — Multi-agent pipeline that structures history, writes separate trend and event-driven outlooks, then merges them with a calibration loop; cuts housing-data MAPE by about 15% over a chain-of-thought baseline, with a much smaller gain on volatile stocks.
- [GLiGuard: schema-conditioned classification for LLM safeguards](https://arxiv.org/abs/2605.07982) — A 0.3B encoder adapted from GLiNER2 that checks safety, refusals, harm categories and jailbreak strategies in one forward pass, matching much larger decoder guards on nine benchmarks at up to 16x throughput and 17x lower latency.

### AI tech releases

- [Interaction models](https://thinkingmachines.ai/blog/interaction-models/) — Thinking Machines' research preview of models trained from scratch for real-time audio, video and text collaboration, using 200ms micro-turns plus a background model for longer reasoning; reports 77.8 on FD-bench V1.5 and 0.40s turn-taking latency for a 276B MoE (12B active).

### AI news

- [Cerebras prices its IPO](https://www.cerebras.ai/press-release/cerebras-systems-announces-pricing-of-initial-public-offering) — Priced at $185 a share to raise $5.55B; the stock jumped about 68% on its Nasdaq debut, valuing the wafer-scale chipmaker near $95B. (not read: fetch limit)
- [Recursive Superintelligence](https://www.recursive.com/) — Richard Socher's new lab says it is building a self-improving "Eureka Machine" that automates generating, testing and validating ideas, starting with AI research, and has released Flint, a 40B coding model meant to run locally.
- [OpenAI reportedly preparing legal action against Apple](https://techcrunch.com/2026/05/14/openai-is-reportedly-preparing-legal-action-against-apple-it-wouldnt-be-the-first-partner-to-feel-burned/) — OpenAI hired outside counsel over the ChatGPT-Siri integration, which it says was buried and fell far short of expected subscription revenue. (not read: fetch limit)
- [Cisco: our path forward](https://blogs.cisco.com/news/our-path-forward) — Cisco cuts about 5% of staff (roughly 4,000 roles) to shift spending toward AI and security while reporting record revenue. (not read: fetch limit)
- [Adaption AutoScientist](https://www.adaptionlabs.ai/blog/autoscientist) — An automated fine-tuning system that co-optimises data and model recipes; Adaption says it beat its in-house researchers, lifting win-rates from 48% to 64%. (not read: fetch limit)
- [Musk and Altman make final pitches to jury](https://www.bloomberg.com/news/articles/2026-05-14/musk-altman-make-final-pitches-to-jury-in-battle-over-openai) — Closing arguments in the case over whether OpenAI's leaders broke commitments to keep it a nonprofit. (not read: paywall)
- [Grok Build CLI](https://x.ai/news/grok-build-cli) — xAI's early-beta terminal coding agent for its top subscription tier, aimed at closing the gap with Claude on coding. (not read: fetch limit)
- [Nebius Q1 2026 results](https://nebius.com/newsroom/nebius-reports-first-quarter-2026-financial-results) — Revenue of $399M, up 684% year on year, and up to 1.2 GW of power and land secured for a new owned AI facility in Pennsylvania. (not read: fetch limit)
- [Wispr in funding talks at $2B value](https://www.bloomberg.com/news/articles/2026-05-12/ai-dictation-startup-wispr-in-funding-talks-at-2-billion-value) — The voice dictation startup is reportedly raising about $260M at nearly triple its late-2025 valuation. (not read: paywall)
- [Former Qwen lead raising for a new lab](https://x.com/theinformation/status/2054645118758433089) — Junyang Lin, who led Alibaba's open Qwen models, is reportedly raising several hundred million dollars at about a $2B valuation. (not read: failed)

## Packages and tools

- [Grok Build](https://x.ai/news/grok-build-cli) — xAI's terminal-based coding agent and CLI (early beta). · area: ai-llm
- [AutoScientist](https://www.adaptionlabs.ai/blog/autoscientist) — Adaption's automated fine-tuning service that co-optimises data and training recipes. · area: ai-llm
- [Wispr Flow](https://wisprflow.ai/) — AI voice dictation app. · area: ai-llm

## Worth learning next

- Study agent memory design: when to store raw artifacts vs text summaries, and how to track which stored state is still current.
- Look at running agent sandboxes as a separate Kubernetes service (Orchard Env style) instead of inside the agent process.
- Compare small encoder classifiers vs LLM-based guards for moderation latency in a Node.js API.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-861-last-week
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e35a0a7df5939a)
