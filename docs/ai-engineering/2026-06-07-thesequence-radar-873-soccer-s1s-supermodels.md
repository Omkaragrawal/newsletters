---
title: "The Sequence Radar #873: Last Week in AI: Soccer, S-1s, and Supermodels"
source: "TheSequence"
date: 2026-06-07
topic: ai-engineering
tags: [ai-news, ai-evals, agent-memory, ai-research, ai-industry, open-weight-models]
link: "https://thesequence.substack.com/p/the-sequence-radar-873-last-week"
gmail_thread: "19ea1c1026deeb41"
---

## Summary

The weekly AI roundup opens with LayerLens's Stratix Cup, a tournament in which 16 frontier models write code to control simulated soccer teams, and argues that evals need interactive arenas, not only static exam-style benchmarks. It then reads the week as models turning into operating layers: Microsoft's seven in-house MAI models at Build, Anthropic's confidential S-1, NVIDIA's Cosmos 3 world models and Nemotron 3 Ultra, and DeepSeek's first outside funding. The research picks lean on memory and continual learning (a "sleep" phase for LLMs and OpenAI's "dreaming" memory for ChatGPT) plus a market-based multi-agent system, followed by releases and funding news. Linked pages were not opened (fetch limit), so link summaries come from the issue's own blurbs.

## Key takeaways

- Static benchmarks measure how a model answers; multi-agent arenas such as simulated soccer expose planning, adapting at halftime, recovering from mistakes and behaving under adversarial pressure, and make failures visible to non-experts.
- Memory is shifting to background consolidation: Google's "sleep" paper distils short-term memories into weights to fight catastrophic forgetting, and ChatGPT's "dreaming" curates past chats in the background for freshness and relevance.
- Economy of Minds replaces a central orchestrator with agents that bid to act and pay each other, letting market selection prune weak agents; it reportedly beats stronger single-model baselines.
- Agent observability is becoming core infrastructure: Coralogix raised $200M on the bet that monitoring autonomous agents is a production need, and ZeroDrift raised a seed round for an inline compliance check on AI-generated messages.
- Compute is the bottleneck behind the money: Alphabet is selling $80B of stock for AI build-out and Google will rent about 110,000 GPUs from SpaceX for roughly $920M a month.

## Links

### Editorial

- [LayerLens Stratix Cup announcement](https://layerlens.ai/blog/stratix-cup-announcement) — Live tournament where 16 models in four groups each write code to run a full soccer team, with a halftime chance to change tactics. (not read: fetch limit)

### AI Research

- [Language Models Need Sleep: Learning to Self-Modify and Consolidate Memories](https://arxiv.org/abs/2606.03979) — Google Research and Cornell propose a sleep stage that consolidates fragile short-term memories into long-term parameters, plus a "dreaming" phase of self-improvement on synthetic data, for continual learning. (not read: fetch limit)
- [Economy of Minds: Emerging Multi-Agent Intelligence with Economic Interactions](https://arxiv.org/abs/2606.02859) — Harvard, MIT, GitHub and others let language agents bid for the right to act and pay peers; successful agents are mutated and bankrupt ones removed, producing multi-step reasoning. (not read: fetch limit)
- [Cosmos 3: Omnimodal World Models for Physical AI](https://arxiv.org/abs/2606.02800) — NVIDIA's Mixture-of-Transformers model handles language, images, video, audio and actions in one framework, replacing separate VLM, video and world-action models. (not read: fetch limit)
- [Qwen-Image-Flash: Beyond Objective Design](https://arxiv.org/abs/2606.03746) — Alibaba's Qwen team shows few-step distillation depends on data mix, step-wise multi-teacher guidance and task mixture, yielding a four-step text-to-image and editing model. (not read: fetch limit)
- [Dreaming: Better memory for a more helpful ChatGPT](https://openai.com/index/chatgpt-memory-dreaming) — OpenAI's new memory design runs a background process that curates and synthesises past conversations, improving recall of facts and preferences as they change. (not read: fetch limit)

### AI Tech Releases

- [NVIDIA Nemotron 3 Ultra](https://developer.nvidia.com/blog/nvidia-nemotron-3-ultra-powers-faster-more-efficient-reasoning-for-long-running-agents/) — Open model tuned for long-running agentic workflows and reasoning. (not read: fetch limit)
- [Microsoft's seven MAI models](https://www.geekwire.com/2026/microsoft-unveils-seven-homegrown-ai-models-in-bid-for-long-term-self-sufficiency/) — Microsoft's in-house model family across reasoning, coding, image, voice and transcription, led by MAI-Thinking-1. (not read: fetch limit)
- [Introducing Gemma 4 12B](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12b/) — DeepMind's multimodal open model small enough to run locally on a laptop. (not read: fetch limit)

### AI News

- [Airbnb's Brian Chesky plans a new AI lab](https://techcrunch.com/2026/06/04/airbnbs-brian-chesky-plans-to-launch-a-new-ai-lab/) — Chesky will fund a separate lab reportedly focused on interaction and design while staying Airbnb's CEO. (not read: fetch limit)
- [Alphabet to sell $80B in stock for AI](https://www.aljazeera.com/economy/2026/6/2/google-parent-alphabet-to-sell-80bn-in-stock-to-fund-ai-plans) — Equity raise, including $10B from Berkshire Hathaway, to fund compute as demand outruns supply. (not read: fetch limit)
- [Coralogix raises $200M](https://coralogix.com/newsroom/coralogix-raises-200m-to-scale-the-observability-backbone-for-the-age-of-ai/) — Series F at a $1.6B valuation, betting that monitoring AI agents becomes core production infrastructure. (not read: fetch limit)
- [ZeroDrift raises $10M](https://techcrunch.com/2026/06/02/zerodrift-raises-10-million-to-protect-ai-models-from-themselves/) — Seed round for a "compliance firewall" that sits between AI systems and users and rewrites non-compliant messages. (not read: fetch limit)
- [Anthropic files a confidential draft S-1](https://www.anthropic.com/news/confidential-draft-s1-sec) — Draft registration for a proposed IPO, days after a large Series H. (not read: fetch limit)
- [Meta Business Agent](https://about.fb.com/news/2026/06/meta-business-agent/) — Paid AI agent that handles customer conversations across WhatsApp, Messenger and Instagram. (not read: fetch limit)
- [DeepSeek nears a ~$7B first funding round](https://www.scmp.com/tech/big-tech/article/3355818/deepseek-nears-us7b-haul-first-ever-funding-round-backing-tencent-catl) — Reported first outside raise led by Tencent and CATL; unconfirmed at the time. (not read: fetch limit)
- [Google to pay SpaceX $920M a month for compute](https://techcrunch.com/2026/06/05/google-will-pay-spacex-920m-per-month-for-compute/) — Bridge capacity of about 110,000 NVIDIA GPUs from October 2026 to June 2029 for Gemini Enterprise demand. (not read: fetch limit)

## Packages and tools

- [Gemma 4 12B](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12b/) — Open multimodal model that runs on a laptop · area: ai-llm
- [Nemotron 3 Ultra](https://research.nvidia.com/labs/nemotron/Nemotron-3-Ultra/) — NVIDIA open model for long-running agents · area: ai-llm
- [Coralogix](https://coralogix.com) — Observability platform positioning itself for AI agent monitoring · area: observability

## Worth learning next

- Continual-learning memory designs for agents: background consolidation vs retrieval over past sessions
- Interactive, multi-agent eval environments versus static benchmark suites
- Running a small open multimodal model (Gemma 4 12B) locally behind a Node.js service

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-873-last-week
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ea1c1026deeb41)
