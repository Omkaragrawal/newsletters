---
title: "The Sequence Radar #811: Last Week in AI: OpenAI's Capital Leap, India's Summit, and the Next Frontier of Models"
source: "TheSequence"
date: 2026-02-22
topic: ml-fundamentals
tags: [ai-news, agent-reliability, ai-infrastructure, research-papers, reinforcement-learning]
link: "https://thesequence.substack.com/p/the-sequence-radar-811-last-week"
gmail_thread: "19c853c8a298f1ff"
---

## Summary

TheSequence's weekly radar. The editorial frames AI as the most capital-intensive infrastructure build in history: OpenAI is reported to be closing the first phase of a roughly $100B round (Amazon, SoftBank, Nvidia, Microsoft), Anthropic shipped Claude Sonnet 4.6 and Google shipped Gemini 3.1 Pro, and the India AI Impact Summit in New Delhi drew more than $250B in infrastructure commitments. The research section covers agent reliability metrics, GLM-5, a cleaned-up Humanity's Last Exam, a hybrid RAG benchmark, experiential RL and emergent multi-agent cooperation, followed by funding and deal news.

## Key takeaways

- Capability gains don't automatically buy reliability: Princeton's study scores 14 agentic models on 12 metrics (consistency, robustness, predictability, safety) and finds reliability improved only slightly as capability rose, so measure repeated-run consistency, not just pass rate.
- GLM-5 uses DeepSeek Sparse Attention to cut long-context training and inference cost, and an asynchronous RL setup that decouples generation from training.
- Benchmarks carry label noise: HLE-Verified repairs wrong problem statements and reference answers in Humanity's Last Exam, so headline scores on unverified sets can mislead.
- HybridRAG-Bench builds multi-hop questions over text plus knowledge graphs from recent papers to limit pretraining contamination when judging what retrieval really adds.
- Experiential RL adds an explicit reflect-and-consolidate loop to RL, improving sample efficiency in sparse-reward and agentic tasks.
- The bottleneck has moved to silicon, power and data centres: Reliance's $110B plan, Neysa's $1.2B neo-cloud financing and Mistral buying Koyeb for serverless compute all point to sovereign, regional AI infrastructure.

## Links

### AI research

- [Towards a Science of AI Agent Reliability](https://arxiv.org/abs/2602.16666) — Princeton paper proposing 12 reliability metrics across consistency, robustness, predictability and safety, and showing small reliability gains across 14 models. (not read: fetch limit)
- [GLM-5: from Vibe Coding to Agentic Engineering](https://arxiv.org/abs/2602.15763) — Zhipu AI and Tsinghua's report on GLM-5, with sparse attention for cheaper long context and asynchronous RL for software-engineering tasks. (not read: fetch limit)
- [HLE-Verified: A Systematic Verification and Structured Revision of Humanity's Last Exam](https://arxiv.org/abs/2602.13964) — Alibaba's two-stage validation and repair of noisy HLE items for more faithful evaluation. (not read: fetch limit)
- [How Much Reasoning Do Retrieval-Augmented Models Add beyond LLMs?](https://arxiv.org/abs/2602.10210) — IBM, MIT and others introduce HybridRAG-Bench for multi-hop reasoning over text and knowledge graphs. (not read: fetch limit)
- [Experiential Reinforcement Learning](https://arxiv.org/abs/2602.13949) — USC, Microsoft and Penn embed an experience, reflection and consolidation loop into RL training. (not read: fetch limit)
- [Multi-agent cooperation through in-context co-player inference](https://arxiv.org/abs/2602.16301) — Google shows training against diverse co-players yields in-context best responses that lead to cooperation. (not read: fetch limit)

### AI tech releases

- [Gemini 3.1 Pro: A smarter model for your most complex tasks](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-1-pro/) — Google's new flagship, reported at 77.1% on ARC-AGI-2 and able to generate animated SVG code from text. (not read: fetch limit)
- [Introducing Claude Sonnet 4.6](https://www.anthropic.com/news/claude-sonnet-4-6) — Anthropic's mid-tier model with stronger computer use and coding and a 1M-token context window in beta. (not read: fetch limit)
- [Tiny Aya](https://docs.cohere.com/docs/tiny-aya) — Cohere's open family of small multilingual models. (not read: fetch limit)

### AI radar

- [OpenAI's new funding round could exceed $100 billion](https://www.pymnts.com/artificial-intelligence-2/2026/openais-new-funding-round-could-exceed-100-billion/) — Report on OpenAI's round at a valuation above $850B with strategic investors. (not read: fetch limit)
- [India AI Impact Summit 2026: the biggest investment announcements](https://www.digit.in/features/general/india-ai-impact-summit-2026-here-are-the-biggest-investment-announcements-by-tech-giants.html) — Roundup of the commitments made at the New Delhi summit. (not read: fetch limit)
- [Freeform raises $67M Series B to scale up laser AI manufacturing](https://techcrunch.com/2026/02/19/freeform-raises-67m-series-b-to-scale-up-laser-ai-manufacturing/) — AI-driven metal 3D printing startup scaling to its multi-laser Skyfall platform. (not read: fetch limit)
- [Reliance unveils $110B AI investment plan](https://techcrunch.com/2026/02/19/reliance-unveils-110b-ai-investment-plan-as-india-ramps-up-tech-ambitions) — Seven-year plan for green-powered gigawatt data centres and a sovereign AI stack via Jio. (not read: fetch limit)
- [World Labs lands $200M from Autodesk](https://techcrunch.com/2026/02/18/world-labs-lands-200m-from-autodesk-to-bring-world-models-into-3d-workflows) — Autodesk invests to bring spatial world models into 3D design workflows. (not read: fetch limit)
- [India's Sarvam wants to bring its AI models to feature phones, cars and smart glasses](https://techcrunch.com/?p=3093888) — Offline edge models with HMD and Bosch, plus Sarvam's own Kaze glasses. (not read: fetch limit)
- [Mistral AI buys Koyeb in first acquisition](https://techcrunch.com/2026/02/17/mistral-ai-buys-koyeb-in-first-acquisition-to-back-its-cloud-ambitions) — Serverless and sandboxing tech folded into Mistral Compute for sovereign European deployment. (not read: fetch limit)
- [SpaceX vets raise $50M Series A for data center links](https://techcrunch.com/2026/02/17/spacex-vets-raise-50m-series-a-for-data-center-links) — Mesh Optical Technologies plans mass-produced optical transceivers for GPU clusters. (not read: fetch limit)
- [Blackstone leads funding of over $1 billion to Neysa](https://www.blackstone.com/news/press-releases/blackstone-leads-funding-of-over-1-billion-to-neysa-to-work-towards-building-indias-leading-ai-infrastructure-platform/) — Equity plus debt for an Indian AI neo-cloud, with Blackstone taking a majority stake. (not read: fetch limit)
- [Peak XV: three new funds for founders in India, APAC and beyond](https://www.peakxv.com/announcement/three-new-funds-for-exceptional-founders-in-india-apac-and-beyond) — $1.3B across seed, venture and APAC funds with a heavy AI focus. (not read: fetch limit)

## Packages and tools

- [Tiny Aya](https://huggingface.co/CohereLabs/tiny-aya-base) — Cohere's open small multilingual model family. · area: ai-llm
- [Koyeb](https://www.koyeb.com) — Serverless deployment platform, now part of Mistral AI. · area: devops-infra

## Worth learning next

- Adding reliability checks (run the same agent task N times, measure variance) to evaluations of LLM features in a backend.
- Sparse attention and why it lowers long-context cost.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-811-last-week
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c853c8a298f1ff)
