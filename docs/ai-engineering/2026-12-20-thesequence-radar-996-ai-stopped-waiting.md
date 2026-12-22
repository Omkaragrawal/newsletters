---
title: "The Sequence Radar - Issue 996: The Week AI Stopped Waiting for Us"
source: "TheSequence"
date: 2026-12-20
topic: ai-engineering
tags: [ai-news, computer-use, decision-models, voice-ai, formal-verification, open-models]
link: "https://thesequence.substack.com/p/the-sequence-radar-the-week-ai-stopped"
gmail_thread: "1a2935834cfe3bb5"
---

## Summary

The weekly roundup's editorial argues that this week's releases start removing the chat "Send" button: OpenAI's Skydive acts on a live stream of your screen and voice while you are still explaining, Thinking Machines' Inkling Interaction is trained to decide when to speak, and Google shipped a batch of models including a duplex live model and a gated cyber model. Its point is that knowing what the user wants is not the same as having permission, so a final confirmation step still matters. The rest covers research papers (formal verification of AI-written code, AI use in science, agentic discovery), model releases (several "decision models" that score options instead of generating text, open-weight MoE models) and funding and industry news.

## Key takeaways

- Real-time agents that act before the instruction is finished make confirmation an explicit design choice: Skydive pauses before sending messages, and the editorial's conclusion is that irreversible actions still need a human "Send" even when the model is 99% sure of intent.
- Decision models are becoming a product category: Gemini Decision 2 and NVIDIA's open 8B Nemotron 3.5 Decision return scores or probabilities over defined options without generating text, which fits agent routing, classification and security checks cheaply.
- Inkling Interaction splits the pretraining loss into "what to say" and "when to say it", and can fork parallel tool-calling branches while still listening; turn-taking is now a trained behaviour, not a client-side heuristic.
- Powerful cyber models are being released behind vetting tiers (Gemini Titanium via Fairwind Beacon, requiring tracked usage), because a researcher's and an attacker's prompts can be identical.
- Formal verification of generated code is moving from research to tooling: Anthropic's Rattle checks programs down to executable bytes, and Meta's Leanified Hoare Logic has Lean's kernel check AI-written proofs.
- Perplexity says 74% of over a quadrillion tokens it processed this year were agent tasks, a sign that agent workloads, not chat, now dominate some products' traffic.

## Links

### Editorial

- [Meet Skydive](https://openai.com/index/meet-skydive/) — OpenAI's ChatGPT desktop (macOS) interface that streams your screen and voice to GPT-6.1 Terra so it can click and type while you talk; OSWorld 2.1 tasks fell from about 11 to 2 minutes at similar accuracy. (not read: from issue text)
- [Thinking Machines launches its real-time model in limited preview](https://techcrunch.com/2026/12/17/thinking-machines-launches-its-real-time-ai-model-in-limited-preview-about-seven-months-after-first-showing-it/) — News coverage of the Inkling Interaction preview. (not read: from issue text)
- [Inkling Interaction](https://thinkingmachines.ai/news/inkling-interaction/) — 410B-parameter always-on voice, video and screen-sharing model trained with separate losses for content and timing; forks parallel streams for tool calls while conversing. Free US playground, API waitlist. (not read: from issue text)
- [Gemini Decision 2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) — Google's decision model that scores text, images, audio, video and PDFs (hundreds of questions about a document in one pass) instead of generating text. (not read: from issue text)
- [Gemini Live Duplex 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) — Model that can see, listen and talk at the same time. (not read: from issue text)
- [Introducing Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) — Faster, cheaper successor to Gemini Hydrogen for high-volume work, coding and parallel subagents, with a 1M-token context; Google ran 25 copies to test a video game. (not read: from issue text)
- [Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) — Frontier cybersecurity model for finding, exploiting and patching vulnerabilities; five research groups reported over 100 new vulnerabilities in 48 hours. (not read: from issue text)
- [Fairwind Beacon program](https://deepmind.google/fairwind-program/) — The access tier that vets organisations and requires them to track who uses Gemini Titanium. (not read: from issue text)
- [Perplexity raises at $35B valuation](https://techcrunch.com/2026/12/14/perplexity-raises-at-35-billion-valuation-with-participation-from-nvidia/) — Funding news with Nvidia participating. (not read: from issue text)

### AI research

- [Leanified Hoare Logic (tech report)](https://github.com/facebookresearch/leanified-hoare-logic/blob/main/docs/lhl-tech-report.pdf) — Meta: a minimal embedding of Hoare logic in Lean so the kernel checks AI-generated program proofs against operational semantics; symbolic methods made proving more efficient, especially for concurrent programs. (not read: from issue text)
- [AI in Science: Early Insights](https://ai.google/static/documents/AIinScience2.0.pdf) — Google, DeepMind and MIT study of over a million Gemini science interactions and 185,000 agent trajectories; scientists report saving about 8 hours a week. (not read: from issue text)
- [Scaling Agentic Discovery Reveals Anomalous Biological Phenomena](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena) — Claude agent teams mining public biology datasets produced about 2.3 million leads, 270 curated conjectures and four verified discoveries; discovery scales with team size and model capability. (not read: from issue text)
- [Rattle](https://github.com/anthropics/rattle) — Anthropic research preview: a Rust-like verified systems language, the AnTT proof assistant and a formal x86-Linux model; demos include a verified zlib faster than libdeflate. (not read: from issue text)
- [Model Specializer: An Agentic System to Democratize LLM Fine-Tuning](https://arxiv.org/abs/2612.25603) — Google Research agent that helps domain experts adapt LLMs, routing between fine-tuning and prompt optimization; improved results in 76% of runs and auditing cut failures from 15% to 5%. (not read: from issue text)

### AI tech releases

- [DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) — Open-weight update with stronger agentic and computer-use skills and parallel tool calls. (not read: from issue text)
- [Nemotron 3.5 Decision](https://developer.nvidia.com/blog/nvidia-nemotron-3-5-decision-brings-fast-accurate-decisions-to-ai-agents/) — NVIDIA's first decision model: open, customisable 8B that returns probabilities over defined options, aimed at agent routing and security checks. (not read: from issue text)
- [EmbeddingGemma for Biomedicine](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/) — Lightweight open multimodal embedding model putting medical images, clinical text and single-cell data in one space for offline search. (not read: from issue text)
- [Mistral 5 Nano and Flash](https://mistral.ai/news/mistral-5/) — Previews of two open-weight MoE models (95B and 422B total parameters) for coding, knowledge work and cyber defence. (not read: from issue text)
- [Muse Glimmer 1.5](https://research.meta.ai/blog/muse-glimmer-1-5) — Meta's Apache 2.0 30B multimodal model for local agentic and coding work with 1M context, plus a new local runtime. (not read: from issue text)

### AI news

- [The new Gemini agent](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/) — Free assistant that runs errands in one continuous conversation and flags inbox and calendar updates. (not read: from issue text)
- [Instinct hotel booking announcement](https://x.com/instinct/status/2132521002462769297) — Hotel booking through Booking.com and Expedia inside a chat assistant. (not read: from issue text)
- [Cloudflare's $8.6B agreement with an AI company](https://www.cloudflare.com/press/press-releases/2026/cloudflare-announces-86-billion-agreement-with-leading-ai-company/) — Seven-year deal, mostly CPU compute infrastructure. (not read: from issue text)
- [Perplexity year-end update](https://x.com/AravSrinivas/status/2132504862579716497) — Revenue up 4.5x, burn down 47%, enterprise 48% of revenue; agent tasks 74% of tokens. (not read: from issue text)
- [Update from Mercor](https://www.mercor.com/blog/update-from-mercor-december-17/) — Mercor on a contained security incident and ending China sales. (not read: from issue text)
- [FT on Google's AI chip allocation](https://www.ft.com/content/7ec715e0-e1f3-42d4-89d1-d5ee9f63baa0) — Report on Sergey Brin's growing control of chip allocation. (not read: paywall)
- [Zellic joining Cognition](https://cognition.ai/blog/zellic-joining-cognition) — Cognition buys a security research firm and its vulnerability-research agent for Devin Security. (not read: from issue text)
- [Goodfire's Series C](https://www.goodfire.com/blog/our-series-c) — $200M for interpretability work on reading models' internal signals. (not read: from issue text)
- [Lutnick stands by Jensen Huang](https://techcrunch.com/2026/12/17/lutnick-stands-by-embattled-nvidia-ceo-jensen-huang/) — Senate testimony amid chip-smuggling scrutiny. (not read: from issue text)
- [Frontier AI security cannot trail capability](https://www.irregular.com/research/frontier-ai-security-cannot-trail-capability) — Irregular's post on its $200M Series B for frontier cyber evaluations and containment. (not read: from issue text)

## Packages and tools

- [Skydive](https://openai.com/index/meet-skydive/) — Real-time computer-use interface in the ChatGPT macOS app. · area: ai-llm
- [Nemotron 3.5 Decision](https://developer.nvidia.com/blog/nvidia-nemotron-3-5-decision-brings-fast-accurate-decisions-to-ai-agents/) — Open 8B decision model for routing and checks. · area: ai-llm
- [DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) — Open-weight model with parallel tool calls. · area: ai-llm
- [Rattle](https://github.com/anthropics/rattle) — Verified systems language and proof tooling (research preview). · area: security
- [Leanified Hoare Logic](https://github.com/facebookresearch/leanified-hoare-logic) — Hoare logic embedded in Lean for checking AI-written proofs. · area: security
- [Lean](https://lean-lang.org/) — Proof assistant whose kernel checks the proofs. · area: utilities

## Worth learning next

- Human-in-the-loop confirmation for agent actions in a Node.js backend: classify actions by reversibility and gate the irreversible ones.
- Using a small classifier or decision model for agent routing instead of a full generative call, and measuring latency and cost.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-the-week-ai-stopped
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2935834cfe3bb5)
