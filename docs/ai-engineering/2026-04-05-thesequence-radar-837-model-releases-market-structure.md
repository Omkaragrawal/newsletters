---
title: "The Sequence Radar #837: Last Week in AI: From Model Releases to Market Structure"
source: "TheSequence"
date: 2026-04-05
topic: ai-engineering
tags: [ai-news, model-releases, open-models, coding-agents, ai-evals, ai-research]
link: "https://thesequence.substack.com/p/the-sequence-radar-837-last-week"
gmail_thread: "19d5d5160a1e0ffd"
---

## Summary

The editorial reads the week as a market-structure week rather than a product week: OpenAI's very large funding round, Microsoft's first-party MAI models for speech, voice and images, Google's open Gemma 4 family and Z.ai's multimodal GLM-5V Turbo all point to AI becoming infrastructure, where the winners are those who can finance, compress, distribute and operate models at scale. The research section covers six papers, including a ServiceNow study showing terminal-only coding agents match richer web and MCP agents on enterprise tasks, Apple's simple self-distillation for code generation, and work on more predictive and reproducible evaluation. The news section is a funding and acquisitions roundup.

## Key takeaways

- A coding agent with only a terminal and direct API access solved 72.7-78.7% of 729 enterprise tasks (ServiceNow, GitLab, ERPNext), far above MCP tool agents (about 33-39%) and on par with GUI web agents, at a fraction of the cost (about $0.09 per task vs about $4 for a web agent): give agents raw APIs and a shell before building elaborate tool layers.
- Fine-tuning a model on its own raw, unverified code outputs (self-distillation) reportedly improves code generation, by sharpening choices at rigid syntax points while keeping variety where several continuations are valid.
- Open models are now part of the deployment stack: Gemma 4 ships 2B and 4B edge models plus a 26B MoE and a 31B dense model under Apache 2.0, with function calling, JSON output and up to 256K context.
- On a fixed annotation budget, collecting more human labels per item (rather than more items) gives more statistically reliable evaluations, especially where annotators disagree.
- Small task-specific forecasting models can match much larger time-series foundation models; context length and forecastability drive results more than size.

## Links

### AI research

- [TRIBE: TRImodal Brain Encoder for whole-brain fMRI response prediction](https://arxiv.org/html/2507.22229v1) — Meta FAIR's model trained on over 1,000 hours of fMRI to predict brain responses to video, audio and language, beating linear encoding models and reproducing classic neuroscience findings in silico. (not read: fetch limit)
- [Terminal Agents Suffice for Enterprise Automation](https://arxiv.org/html/2604.00073v1) — ServiceNow and Mila show a terminal-plus-API coding agent matches or beats web and MCP agents on 729 tasks across ServiceNow, GitLab and ERPNext; Gemini 3.1 Pro reaches 77.5% at about $0.09 per task.
- [QUITOBENCH: A High-Quality Open Time Series Forecasting Benchmark](https://arxiv.org/html/2603.26017v1) — Ant Group's regime-balanced forecasting benchmark built from Alipay traffic, finding smaller task-specific models can match foundation models. (not read: fetch limit)
- [Embarrassingly Simple Self-Distillation Improves Code Generation](https://arxiv.org/html/2604.01193v1) — Apple fine-tunes models on their own unverified code samples and reports clear code-generation gains. (not read: fetch limit)
- [General scales unlock AI evaluation with explanatory and predictive power](https://arxiv.org/html/2503.06378v2) — Proposes 18 rubrics that profile both task demands and model abilities, predicting performance on unseen tasks better than benchmark aggregates. (not read: fetch limit)
- [Forest vs Tree: The (N, K) Trade-off in Reproducible ML Evaluation](https://ojs.aaai.org/index.php/AAAI/article/view/39659) — Studies items versus annotations per item under a fixed budget and favours more annotations per item for reliable evaluation. (not read: fetch limit)

### AI tech releases

- [Microsoft's three new MAI models](https://microsoft.ai/news/today-were-announcing-3-new-world-class-mai-models-available-in-foundry/) — MAI-Transcribe-1, MAI-Voice-1 and MAI-Image-2 for transcription, voice and image generation, available in Foundry. (not read: fetch limit)
- [Gemma 4](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/) — Google's open model family in four sizes (2B and 4B edge models, 26B MoE, 31B dense) under Apache 2.0, with reasoning, function calling, structured JSON output, image and video input and up to 256K context.
- [GLM-5V Turbo announcement](https://x.com/Zai_org/status/2039371126984360085) — Z.ai's open multimodal model aimed at coding over screens and files and agent scenarios. (not read: failed)
- [Trinity Large Thinking](https://www.arcee.ai/blog/trinity-large-thinking) — Arcee AI open-sources its largest reasoning model built for agent use. (not read: fetch limit)

### AI news

- [OpenAI: accelerating the next phase of AI](https://openai.com/index/accelerating-the-next-phase-ai/) — OpenAI's announcement of a $122B round at an $852B valuation to scale compute, the API and Codex. (not read: fetch limit)
- [Sarvam AI raises at a $1.5B valuation](https://www.bloomberg.com/news/articles/2026-04-02/india-ai-startup-sarvam-raises-funds-at-1-5-billion-valuation) — India's voice-first, multilingual model maker (22 Indian languages) nears a $300-350M raise led by Bessemer. (not read: failed)
- [OpenAI acquires TBPN](https://openai.com/index/openai-acquires-tbpn/) — OpenAI's first media acquisition, a daily tech and business show. (not read: fetch limit)
- [Yupp wind-down](https://blog.yupp.ai/winddown) — The crowdsourced model-evaluation startup shuts down within a year, citing weak product-market fit as feedback shifted to agents and experts. (not read: fetch limit)
- [ScaleOps Series C](https://scaleops.com/blog/scaleops-series-c/) — $130M for a platform that reallocates Kubernetes cloud and AI compute in real time, claiming up to 80% cost cuts. (not read: fetch limit)
- [Rebellions pre-IPO round](https://rebellions.ai/newsroom/rebellions-closes-400-million-pre-ipo-and-launches-rebelrack-and-rebelpod-to-accelerate-global-expansion/) — The Korean AI-chip startup raises $400M and launches new inference infrastructure products. (not read: fetch limit)
- [Mistral raises $830M in debt](https://www.reuters.com/business/finance/frances-mistral-raises-830-million-debt-ai-data-centre-build-up-2026-03-30/) — Debt financing for an Nvidia-powered data center near Paris. (not read: failed)
- [Qodo Series B](https://www.qodo.ai/blog/qodo-70m-series-b-shift-to-artificial-wisdom/) — $70M for an AI code review and governance platform that checks AI-written code against company standards. (not read: fetch limit)
- [Starcloud Series A](http://businesswire.com/news/home/20260330024111/en/Starcloud-Raises-%24170M-Series-A-at-%241.1bn-Valuation-Led-by-Benchmark-and-EQT-Ventures) — $170M at a $1.1B valuation for orbital data centers. (not read: fetch limit)
- [Anthropic's acquisition of Coefficient Bio](https://www.rdworldonline.com/anthropics-400m-acquisition-of-coefficient-bio-signals-a-deeper-push-into-drug-discovery/) — About $400M in stock for a small biology-AI team joining Anthropic's life sciences group. (not read: fetch limit)

## Packages and tools

- [Gemma 4](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/) — Google's Apache 2.0 open models (2B to 31B) with function calling and 256K context · area: ai-llm
- [ScaleOps](https://scaleops.com/) — Automated resource management for Kubernetes cloud and AI workloads · area: devops-infra
- [Qodo](https://www.qodo.ai/) — AI code review and governance for AI-generated code · area: ai-llm

## Worth learning next

- Exposing a backend's own APIs and a CLI to coding agents instead of wrapping every action as an MCP tool, and measuring cost per task.
- Running a small open model (Gemma 4 2B/4B) locally for structured JSON extraction.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-837-last-week
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d5d5160a1e0ffd)
