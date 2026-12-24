---
title: "The Sequence Radar #791: The Eastern Surge & The Silicon Valley Shuffle"
source: "TheSequence"
date: 2026-01-18
topic: ai-engineering
tags: [ai-news, deepseek, mixture-of-experts, research-papers, model-releases, embeddings]
link: "https://thesequence.substack.com/p/the-sequence-radar-791-the-eastern"
gmail_thread: "19bd102f6b563962"
---

## Summary

TheSequence's weekly radar for mid-January 2026. The editorial leads with DeepSeek's Engram paper, which offloads static N-gram knowledge to an O(1) hashed lookup table so mixture-of-experts layers can spend capacity on reasoning. It also covers Chinese model momentum (Baidu Ernie 5.0 topping LMArena's Chinese models, Zhipu's GLM-Image trained entirely on Huawei Ascend chips), two Thinking Machines co-founders returning to OpenAI, and OpenAI leading a round in the ultrasound brain-computer-interface startup Merge Labs. The research list adds tournament-ranked RL for open-ended agents, fully synthetic competitive-programming data, TranslateGemma, Qwen3-VL embedding and reranker models and Ministral 3, followed by releases (Cowork, MedGemma 1.5) and a long funding round-up.

## Key takeaways

- Engram separates memorisation from reasoning: hashed N-gram lookups handle static facts in O(1), and a U-shaped scaling law put the best loss at roughly 20-25% of sparse parameters allocated to this memory module.
- Sparsity is not only about routing tokens to experts; it can also route kinds of work (lookup vs computation) to different mechanisms.
- For open-ended agent tasks without a clean scalar reward, ArenaRL ranks rollouts against each other in a seeded single-elimination tournament instead of scoring each one, avoiding "discrimination collapse".
- Fully synthetic task, solution and test generation (SynthSmith/X-Coder) reached state of the art on LiveCodeBench, cutting reliance on scarce real competition data.
- Qwen3-VL-Embedding/Reranker put text, images, video and visual documents in one vector space, trained from contrastive pre-training to distillation from a cross-encoder reranker, a pattern worth copying for multimodal RAG.
- Hardware sovereignty is real: GLM-Image was trained end to end on Huawei Ascend chips.

## Links

### AI Research

- [Conditional Memory via Scalable Lookup (Engram)](https://arxiv.org/html/2601.07372v1) — DeepSeek and Peking University's hashed N-gram memory module that offloads static knowledge from Transformer computation and beats MoE baselines on reasoning and long-context tasks. (not read: from issue text)
- [ArenaRL](https://arxiv.org/html/2601.06487v1) — Alibaba's Tongyi DeepResearch replaces scalar rewards with tournament-based relative ranking for open-ended agents, beating RL baselines on Open-Travel and Open-DeepResearch. (not read: from issue text)
- [X-Coder](https://arxiv.org/html/2601.06953v1) — Tsinghua, Microsoft and Wuhan University generate synthetic competitive-programming tasks, solutions and tests for SFT and RL. (not read: from issue text)
- [TranslateGemma](https://blog.google/innovation-and-ai/technology/developers-tools/translategemma/) — Google's open translation models fine-tuned from Gemma 3 with synthetic and human parallel data plus RL, improving across 55 language pairs. (not read: from issue text)
- [Qwen3-VL-Embedding and Qwen3-VL-Reranker](https://arxiv.org/abs/2601.04720) — Unified multimodal embedding and reranking models scoring at the top of MMEB-V2. (not read: from issue text)
- [Ministral 3](https://arxiv.org/html/2601.08584v1) — Mistral's 3B, 8B and 14B models made by cascade distillation, in base, instruct and reasoning variants. (not read: from issue text)

### AI Tech Releases

- [Claude Cowork](https://website.claude.com/blog/cowork-research-preview) — Anthropic's agent for productivity tasks. (not read: from issue text)
- [MedGemma 1.5 and MedASR](https://research.google/blog/next-generation-medical-image-interpretation-with-medgemma-15-and-medical-speech-to-text-with-medasr/) — Google's updated medical image model and medical speech-to-text. (not read: from issue text)
- [GLM-Image](https://z.ai/blog/glm-image) — Z.ai's open-source high-fidelity image generation model. (not read: from issue text)
- [ERNIE 5.0-0110 on LMArena](https://ernie.baidu.com/blog/posts/ernie-5.0-0110-release-on-lmarena/) — Baidu's flagship natively multimodal model and its leaderboard results. (not read: from issue text)

### AI Radar

- [Mira Murati on co-founder departures](https://x.com/miramurati/status/2011577319295692801) and [Thinking Machines Lab](https://thinkingmachines.ai/) — Two co-founders leave for OpenAI. (not read: from issue text)
- [OpenAI partners with Cerebras](https://www.cerebras.ai/blog/openai-partners-with-cerebras-to-bring-high-speed-inference-to-the-mainstream) — A reported $10B compute deal for fast inference. (not read: from issue text)
- [Type One Energy raises $87M](https://techfundingnews.com/bill-gates-backed-type-one-energy-snaps-87m-as-fusion-power-moves-closer-to-the-grid/) — Stellarator fusion funding ahead of a Series B. (not read: from issue text)
- [DepthFirst Series A](https://depthfirst.com/post/depthfirst-announces-40m-series-a-to-secure-the-worlds-software) — $40M for an AI codebase-security platform. (not read: from issue text)
- [WitnessAI raises $58M](https://witness.ai/resources/witnessai-raises-58-million-for-global-expansion-and-announces-new-ways-to-secure-ai-agents/) — Enterprise AI usage visibility and governance, including securing agents. (not read: from issue text)
- [VoiceRun seed funding](https://voicerun.com/announcements/seed-funding/) — $5.5M for a serverless voice-agent platform. (not read: from issue text)
- [SkyFi](https://skyfi.com/) — Satellite imagery marketplace raising $12.7M. (not read: from issue text)
- [ElevenLabs passes $330M ARR](https://theaiinsider.tech/2026/01/14/elevenlabs-surpasses-330m-arr-as-enterprise-adoption-of-voice-ai-accelerates/) — Voice AI revenue milestone. (not read: from issue text)
- [Deepgram Series C](https://deepgram.com/learn/scott-announcement-deepgram-raises-series-c) — $130M at a $1.3B valuation plus an acquisition. (not read: from issue text)
- [Superorganism](https://www.superorganism.com/) — A $25M fund for biodiversity startups. (not read: from issue text)
- [BlackRock-Microsoft AI partnership raises $12.5B](https://www.bloomberg.com/news/articles/2026-01-15/blackrock-microsoft-ai-partnership-raises-12-5-billion-so-far) — Capital for data centres and energy. (not read: paywall)
- [TSMC beats estimates](https://finance.yahoo.com/news/tsmc-strong-outlook-shores-hopes-072434087.html) — Profits as a signal of AI hardware demand. (not read: from issue text)
- [US-Taiwan chips deal](https://www.cnbc.com/2026/01/15/us-taiwan-chips-deal-china.html) and [Taiwan Ministry of Economic Affairs](https://www.moea.gov.tw/Mns/english/) — A $250B investment plan for US semiconductor manufacturing. (not read: from issue text)
- [Investing in Merge Labs](https://openai.com/index/investing-in-merge-labs/) — OpenAI backs a non-invasive ultrasound BCI startup. (not read: from issue text)
- [Wikipedia owner signs AI content deals](https://www.reuters.com/business/retail-consumer/wikipedia-owner-signs-microsoft-meta-ai-content-training-deals-2026-01-15/) — Licensing with Amazon, Meta, Microsoft and Perplexity. (not read: from issue text)
- [Parloa Series D](https://www.parloa.com/parloa-series-d-momentum/) — $350M at a $3B valuation for agentic customer service. (not read: from issue text)
- [Replit mobile vibe-coding launch and funding talks](https://www.cnbc.com/2026/01/15/ai-startup-replit-launches-feature-to-vibe-code-mobile-apps.html) — Reportedly near a $9B valuation. (not read: from issue text)
- [RunPod hits $120M ARR](https://techcrunch.com/2026/01/16/ai-cloud-startup-runpod-hits-120m-in-arr-and-it-started-with-a-reddit-post/) — GPU cloud that began from a Reddit post. (not read: from issue text)

## Packages and tools

- [TranslateGemma](https://blog.google/innovation-and-ai/technology/developers-tools/translategemma/) — Open machine-translation models built on Gemma 3. · area: ai-llm
- [Qwen3-VL-Embedding](https://arxiv.org/abs/2601.04720) — Multimodal embedding and reranker models for text, image and video retrieval. · area: ai-llm
- [Ministral 3](https://arxiv.org/html/2601.08584v1) — Small Mistral models (3B/8B/14B) in base, instruct and reasoning variants. · area: ai-llm
- [GLM-Image](https://z.ai/blog/glm-image) — Open-source image generation model from Z.ai. · area: ai-llm
- [MedGemma 1.5](https://research.google/blog/next-generation-medical-image-interpretation-with-medgemma-15-and-medical-speech-to-text-with-medasr/) — Medical image interpretation model from Google. · area: ai-llm

## Worth learning next

- Mixture-of-experts basics and how memory/lookup modules like Engram change the compute budget.
- Multimodal embeddings plus reranking for RAG over PDFs and screenshots.
- Relative (pairwise or tournament) reward signals for evaluating agent outputs without a ground truth.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-791-the-eastern
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bd102f6b563962)
