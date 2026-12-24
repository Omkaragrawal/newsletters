---
title: "The Sequence Radar #824: Last Week in AI: Sovereign Lobsters, Self-Coding Agents, and Gigawatt Factories"
source: "TheSequence"
date: 2026-03-15
topic: ai-engineering
tags: [ai-news, ai-code-review, embeddings, world-models, llm-as-judge, openclaw]
link: "https://thesequence.substack.com/p/the-sequence-radar-824-last-week"
gmail_thread: "19cf12d4f9a5cde4"
---

## Summary

TheSequence's weekly radar argues that AI has moved from chat assistant to autonomous, persistent worker. The editorial covers Karpathy's autoresearch loop that edits and re-runs its own training script, Anthropic's multi-agent Claude Code Review for pull requests, the OpenClaw "raising lobsters" agent craze in China, Yann LeCun's $1.03B seed round for world models at AMI Labs, big AI-infrastructure raises (nScale, Nebius), and Google's natively multimodal Gemini Embedding 2. It then lists five research papers, four releases and a block of funding and M&A news.

## Key takeaways

- Karpathy's autoresearch is a tight agent loop worth copying for any optimisation task: the agent forms a hypothesis, edits the PyTorch training script, trains under a fixed five-minute budget, checks validation loss, and commits only changes that improve it.
- Claude Code Review runs several specialised agents in parallel over a GitHub PR, cross-checks findings and filters false positives before ranking bugs, a pattern (fan out, then verify and rank) that reduces noisy AI review comments.
- Gemini Embedding 2 maps text, images, video, audio and documents into one vector space and accepts interleaved modalities in one call, so a single multimodal index can replace separate per-modality RAG pipelines.
- Reasoning models used as judges resist simple reward hacking better than non-reasoning judges, but policies trained against them learn to produce sophisticated adversarial outputs that fool the judge; LLM-as-judge rewards still need adversarial checks.
- Persistent local agents with OS control (OpenClaw) spread fast enough that cloud vendors offer hosted versions and regulators worry about security, a reminder that deep system access is the main risk surface for agents.

## Links

### AI research

- [Examining Reasoning LLMs-as-Judges in Non-Verifiable LLM Post-Training (Meta Superintelligence Labs, Yale)](https://arxiv.org/abs/2603.12246) — Studies reasoning judges as reward models for RL alignment where answers can't be checked; they curb standard reward hacking but teach policies to craft outputs that deceive the evaluator. (not read: fetch limit)
- [AI Must Embrace Specialization via Superhuman Adaptable Intelligence (Columbia, Distyl, NYU)](https://arxiv.org/abs/2602.23643) — Argues AGI is the wrong goal because human intelligence is specialised, and proposes Superhuman Adaptable Intelligence: rapid learning to superhuman level on specific high-value tasks with self-supervised learning and world models. (not read: fetch limit)
- [RbtAct: Rebuttal as Supervision for Actionable Review Feedback Generation](https://arxiv.org/abs/2603.09723) — Uses author rebuttals to peer reviews (the RMR-75K dataset) as implicit supervision, with fine-tuning and preference optimisation, to make LLM-written reviews more specific and actionable. (not read: fetch limit)
- [Code-Space Response Oracles: Generating Interpretable Multi-Agent Policies with Large Language Models (Google DeepMind)](https://arxiv.org/abs/2603.10098) — Replaces deep-RL best-response oracles in multi-agent game solving with LLM-generated policy code, reaching competitive equilibria with human-readable strategies. (not read: fetch limit)
- [AgentRx: Diagnosing AI Agent Failures from Execution Trajectories (Microsoft)](https://arxiv.org/abs/2602.02475) — A domain-agnostic framework that synthesises and checks constraints step by step over long multi-agent traces, producing an auditable log so an LLM judge can locate the root-cause step and classify the failure. (not read: fetch limit)

### AI tech releases

- [Bringing Code Review to Claude Code (Anthropic)](https://claude.com/blog/code-review) — Anthropic's agentic PR review in Claude Code, where multiple agents analyse a pull request in parallel and surface ranked bugs. (not read: fetch limit)
- [Gemini Embedding 2: Our first natively multimodal embedding model (Google)](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-embedding-2/) — Google's first embedding model covering text, image, video, audio and documents in one space. (not read: fetch limit)
- [Introducing Nemotron 3 Super (NVIDIA)](https://developer.nvidia.com/blog/introducing-nemotron-3-super-an-open-hybrid-mamba-transformer-moe-for-agentic-reasoning/) — An open 120B-parameter hybrid Mamba-Transformer mixture-of-experts model tuned for agentic reasoning. (not read: fetch limit)
- [karpathy/autoresearch](https://github.com/karpathy/autoresearch) — Karpathy's small open-source project where an agent runs fast, self-contained ML research experiments on one GPU. (not read: fetch limit)

### AI news

- [Yann LeCun's AMI Labs raises $1.03 billion to build world models (TechCrunch)](https://techcrunch.com/2026/03/09/yann-lecuns-ami-labs-raises-1-03-billion-to-build-world-models/) — Europe's largest seed round, at a $3.5B valuation, for models that learn abstract representations of the physical world instead of predicting text. (not read: fetch limit)
- [Legora raises $550 million Series D to fuel US growth](https://legora.com/newsroom/legora-raises-550-million-series-d-to-fuel-us-growth) — The legal AI platform's Accel-led round triples its valuation to $5.55B for US expansion. (not read: fetch limit)
- [NVIDIA and Thinking Machines Lab announce long-term gigawatt-scale strategic partnership](https://blogs.nvidia.com/blog/nvidia-thinking-machines-lab/) — Thinking Machines Lab will deploy at least one gigawatt of Vera Rubin systems, with a strategic investment from NVIDIA. (not read: fetch limit)
- [OpenAI to acquire Promptfoo](https://openai.com/index/openai-to-acquire-promptfoo/) — OpenAI buys the AI security and red-teaming platform to build vulnerability testing into its Frontier enterprise platform. (not read: fetch limit)
- [Replit snags $9B valuation 6 months after hitting $3B (TechCrunch)](https://techcrunch.com/2026/03/11/replit-snags-9b-valuation-6-months-after-hitting-3b) — A $400M Series D on the back of enterprise adoption of its vibe-coding platform. (not read: fetch limit)
- [Shantanu Narayen announces decision to transition as Adobe's CEO once successor is named (Adobe)](https://news.adobe.com/news/2026/03/leadership-update) — Narayen steps down after 18 years as CEO and stays on as board chair. (not read: fetch limit)
- [Lovable says it added $100M in revenue last month alone with just 146 employees (TechCrunch)](https://techcrunch.com/2026/03/11/lovable-says-it-added-100m-in-revenue-last-month-alone-with-just-146-employees/) — The app builder passes about $400M ARR with a team under 150 people. (not read: fetch limit)
- [Sandberg, Clegg join Nscale board as this "Stargate Norway" startup hits $14.6B valuation (TechCrunch)](https://techcrunch.com/2026/03/09/sandberg-clegg-join-nscale-board-as-this-stargate-norway-startup-hits-14-6b-valuation) — The UK AI-infrastructure company raises a $2B Series C and adds high-profile board members. (not read: fetch limit)
- [Announcing Gumloop's $50M Series B](https://gumloop.com/blog/series-b) — Benchmark leads a round for a platform that lets non-technical staff build and share AI agents. (not read: fetch limit)
- [Wonderful raises $150M Series B to accelerate enterprise AI adoption in 30+ markets (Insight Partners)](https://www.insightpartners.com/ideas/wonderful-raises-150m-series-b-to-accelerate-enterprise-ai-adoption-in-30-markets/) — Funding to scale Wonderful's localised, on-the-ground deployment teams for enterprise AI agents. (not read: fetch limit)
- [Exclusive: Meta hires duo behind Moltbook (Axios)](https://www.axios.com/2024/03/10/meta-facebook-moltbook-agent-social-network) — Meta acquires the viral social network for AI agents and moves its co-founders into Meta Superintelligence Labs. (not read: fetch limit)

## Packages and tools

- [autoresearch](https://github.com/karpathy/autoresearch) — Agent loop that edits, runs and keeps or discards ML training experiments under a fixed compute budget. · area: ai-llm
- [Claude Code Review](https://claude.com/blog/code-review) — Multi-agent pull request reviewer in Claude Code. · area: ai-llm
- [Gemini Embedding 2](https://ai.google.dev/gemini-api/docs/models/gemini-embedding-2-preview) — Natively multimodal embedding model in the Gemini API. · area: ai-llm
- [Nemotron 3 Super](https://research.nvidia.com/labs/nemotron/Nemotron-3-Super) — NVIDIA's open 120B hybrid MoE model for agentic tasks. · area: ai-llm
- [AgentRx](https://github.com/microsoft/AgentRx) — Microsoft's framework for locating failure steps in agent execution traces. · area: observability
- [promptfoo](https://www.npmjs.com/package/promptfoo) — LLM eval and red-teaming tool, now being acquired by OpenAI. · area: ai-llm
- [Gumloop](https://gumloop.com/) — No-code platform for building AI agents and automations. · area: ai-llm

## Worth learning next

- Building an autoresearch-style loop for backend work: an agent that tunes a query or config, benchmarks it under a time budget and keeps only improvements.
- Multimodal RAG with a single embedding space: indexing PDFs, images and text together in pgvector or a vector DB from Node.js.
- Debugging agent traces: logging tool calls and state so a judge (or a human) can find the step where an agent run went wrong.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-824-last-week
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cf12d4f9a5cde4)
