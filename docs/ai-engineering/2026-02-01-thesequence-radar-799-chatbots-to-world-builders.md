---
title: "The Sequence Radar #799: The Week AI Leveled Up: From Chatbots to World Builders"
source: "TheSequence"
date: 2026-02-01
topic: ai-engineering
tags: [ai-news, multi-agent, world-models, reasoning-models, reinforcement-learning, ai-research]
link: "https://thesequence.substack.com/p/the-sequence-radar-799-the-week-ai"
gmail_thread: "19c1917941a6c6c2"
---

## Summary

The editorial frames the week as a move from chat to agents and simulation: Moonshot's Kimi K2.5 coordinates swarms of sub-agents, Google opened Project Genie (interactive generated worlds) to US subscribers, Alibaba released the trillion-parameter Qwen3-Max Thinking and the Qwen3-ASR speech family, and OpenAI launched Prism, a LaTeX-native science workspace on GPT-5.2. The research section covers self-generated curricula for reasoning, what makes RL-trained agents generalise, a data-science agent benchmark, multilingual scaling laws, AlphaGenome and Qwen3-ASR. The radar lists the week's funding and deals.

## Key takeaways

- Kimi K2.5 reportedly runs up to 100 sub-agents in parallel and up to 1,500 tool calls in one session, a sign that agent orchestration is moving into the model itself.
- Test-time compute (a dedicated "thinking" mode) is now a standard feature of flagship models from labs outside the US, not a Western-only edge.
- SOAR: a teacher model that writes "stepping stone" problems, rewarded by the student's real progress on hard tasks, gets a model past reasoning plateaus; useful problem structure matters more than correct solutions.
- RL-trained agents generalise to new domains better when training states are information-rich and plans are complex; injecting goal-irrelevant noise into observations (state randomisation) preserves cross-domain performance.
- Agent benchmarks must force the agent to actually use the data: DSGym runs tasks in isolated, reproducible environments, and fine-tuning small models on execution-verified trajectories lets them compete with GPT-4o.
- ATLAS scaling laws model cross-lingual transfer and data repetition, giving a rule for when to pretrain from scratch versus fine-tune for a new language.

## Links

### AI research

- [Teaching Models to Teach Themselves: Reasoning at the Edge of Learnability](https://arxiv.org/abs/2601.18778) — MIT, Meta FAIR and NYU's SOAR meta-RL framework, where a teacher generates intermediate problems and is rewarded by the student's measured progress. (not read: fetch limit)
- [Paying Less Generalization Tax](https://arxiv.org/abs/2601.18217) — Cross-domain study of RL training for LLM agents that links generalisation to state richness and planning complexity and proposes state randomisation. (not read: fetch limit)
- [DSGym](https://arxiv.org/abs/2601.16344) — Standardised framework for evaluating and training data-science agents in isolated execution environments, with new bioinformatics and predictive-modelling suites. (not read: fetch limit)
- [ATLAS: Adaptive Transfer Scaling Laws](https://arxiv.org/abs/2510.22037) — Multilingual scaling laws that account for cross-lingual transfer and data repetition, plus a language-transfer matrix quantifying the curse of multilinguality. (not read: fetch limit)
- [Advancing regulatory variant effect prediction with AlphaGenome](https://pubmed.ncbi.nlm.nih.gov/41606153/) — DeepMind's DNA model that takes 1 Mb of sequence and predicts thousands of genomic tracks at base-pair resolution to score non-coding variants. (not read: fetch limit)
- [Qwen3-ASR Technical Report](https://arxiv.org/abs/2601.21337) — Two speech recognition models (1.7B and 0.6B) and a non-autoregressive forced aligner built on Qwen3-Omni, covering 50+ languages and dialects. (not read: fetch limit)

### AI tech releases

- [Kimi K2.5: Visual Agentic Intelligence](https://www.kimi.com/blog/kimi-k2-5) — Moonshot's natively multimodal open model with the agent-swarm mode. (not read: fetch limit)
- [Qwen3-Max-Thinking](https://www.alibabacloud.com/blog/pushing-qwen3-max-thinking-beyond-its-limits_602834) — Alibaba's flagship reasoning model with a visible thinking mode and native tool use. (not read: fetch limit)
- [Introducing Prism](https://openai.com/index/introducing-prism/) — OpenAI's free, LaTeX-native workspace for drafting papers, managing citations and solving equations with GPT-5.2. (not read: fetch limit)
- [Project Genie](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/project-genie/) — Google DeepMind's prototype for prompting interactive, playable worlds with Genie 3. (not read: fetch limit)

### AI radar

- [SpaceX and xAI in merger talks](https://www.engadget.com/big-tech/elon-musks-spacex-and-xai-are-reportedly-holding-merger-talks-211740150.html) — Reported talks to fold xAI into SpaceX ahead of a planned IPO. (not read: fetch limit)
- [Amazon in talks to invest in OpenAI](https://axios.com/2026/01/29/ai-amazon-openai-microsoft/) — Amazon negotiating to invest up to $50B in OpenAI. (not read: fetch limit)
- [Flapping Airplanes and research-driven AI](https://techcrunch.com/2026/01/29/flapping-airplanes-and-the-promise-of-research-driven-ai/) — New lab out of stealth with a $180M seed to pursue efficiency-focused architectures. (not read: fetch limit)
- [Tesla invested $2B in xAI](https://techcrunch.com/2026/01/28/tesla-invested-2b-in-elon-musks-xai) — Disclosed in a regulatory filing. (not read: fetch limit)
- [Handshake acquires Cleanlab](https://cleanlab.ai/blog/handshake-acquires-cleanlab/) — Cleanlab's CEO letter on joining the data-labelling company to bring its automated data-quality tools in-house. (not read: fetch limit)
- [Modelence raises $13M](https://www.techcrunch.com/2026/01/28/modelence-raises-13-million-to-smooth-out-the-vibe-coding-stack/) — YC startup building a standard backend stack for AI-generated ("vibe-coded") apps. (not read: fetch limit)
- [Risotto raises $10M seed](https://techcrunch.com/?p=3086554) — AI help desk that resolves IT and HR tickets automatically. (not read: fetch limit)
- [CVector raises $5M](https://techcrunch.com/2026/01/26/ai-startup-cvector-raises-5m-for-its-industrial-nervous-system) — Industrial AI that optimises manufacturing plant operations in real time. (not read: fetch limit)
- [Waymo seeking about $16B](https://www.bloomberg.com/news/articles/2026-01-31/waymo-seeking-about-16-billion-near-110-billion-valuation) — Round that would value the robotaxi company above $100B. (not read: paywall)
- [Perplexity's $750M Azure deal](https://bloomberg.com/news/articles/2026-01-29/perplexity-inks-microsoft-ai-cloud-deal-amid-dispute-with-amazon) — Perplexity adds Microsoft Azure as a cloud provider alongside AWS. (not read: paywall)
- [NVIDIA invests $2B in CoreWeave](https://nvidianews.nvidia.com/news/nvidia-and-coreweave-strengthen-collaboration-to-accelerate-buildout-of-ai-factories) — Investment to speed CoreWeave's buildout of large AI data centres. (not read: fetch limit)
- [Synthesia hits $4B valuation](https://techcrunch.com/2026/01/26/synthesia-hits-4b-valuation-lets-employees-cash-in) — Series E for the AI video company, with an employee liquidity programme. (not read: fetch limit)

## Packages and tools

- [Kimi K2.5](https://huggingface.co/moonshotai/Kimi-K2.5) — Moonshot's open-weight multimodal model with agent-swarm orchestration. · area: ai-llm
- [Qwen3-ASR](https://github.com/QwenLM/Qwen3-ASR) — Open speech recognition models (1.7B, 0.6B) and forced aligner. · area: ai-llm
- [Cleanlab](https://github.com/cleanlab/cleanlab) — Open-source library for finding label errors and data-quality issues; company acquired by Handshake. · area: ai-llm

## Worth learning next

- Patterns for orchestrating parallel sub-agents (fan-out, tool-call budgets, merging results) in a Node.js agent service.
- How to build execution-verified eval environments for your own agents, as DSGym does for data-science tasks.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-799-the-week-ai
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c1917941a6c6c2)
