---
title: "The Sequence Radar #853: Last Week in AI: The Great AI Fundraising Wars and a New Frontier Lab"
source: "TheSequence"
date: 2026-05-03
topic: ai-engineering
tags: [ai-news, ai-research, multi-agent, ai-infrastructure, legal-ai]
link: "https://thesequence.substack.com/p/the-sequence-radar-853-last-week"
gmail_thread: "19ded4e5d2260d7c"
---

## Summary

TheSequence's weekly radar for the end of April 2026. The editorial argues that frontier AI has turned into a capital-formation contest: Anthropic weighing a round of $40-50B that could value it above $900B, Google and Amazon pledging up to $40B and $25B, OpenAI loosening its Microsoft exclusivity to buy compute elsewhere, Legora's extended Series D against Harvey in legal AI, and David Silver's Ineffable Intelligence raising a $1.1B seed for experience-driven reinforcement learning. The research section covers six papers on agent-native research artifacts, a multimodal agent model, token-level length control, synthetic computers for training productivity agents, multi-agent video storytelling and latent-space recursive multi-agent systems. Releases include NVIDIA Nemotron 3 Nano Omni, Claude Security (beta) and Claude for Creative Work.

## Key takeaways

- The competitive question for frontier labs has shifted from "best model" to "best stack": capital structure, compute supply (Broadcom, CoreWeave, Trainium, own data centres), cloud distribution, developer wedge and enterprise trust.
- Multi-agent systems can coordinate in latent space instead of text: RecursiveMAS links agents with a lightweight module and shared gradient credit assignment, cutting latency and tokens versus text-passing agents.
- Generation length can be predicted per token as a value function (LenVM), which gives a dial for trading answer quality against inference cost without labelled data.
- Training data for computer-use agents is increasingly synthetic: Microsoft builds user-specific fake computers (folders, documents) and runs long-horizon tasks in them to generate experience.
- Vertical AI is consolidating into "operating systems for professional work": Legora passed $100M ARR across 1,000+ organisations at a $5.6B valuation; Harvey sits at $11B.
- OpenAI models, Codex and a new Bedrock Managed Agents service now run on AWS Bedrock after the Microsoft exclusivity ended, widening model choice for AWS shops.

## Links

### AI Research

- [The Last Human-Written Paper: Agent-Native Research Artifacts](https://arxiv.org/abs/2604.24658) — Proposes the Agent-Native Research Artifact, a four-layer package (scientific logic, executable code, branching exploration history, grounded evidence) that replaces narrative papers so agents can extract, reproduce and extend research more reliably. (not read: fetch limit)
- [GLM-5V-Turbo: Toward a Native Foundation Model for Multimodal Agents](https://arxiv.org/abs/2604.26752) — Z.ai and Tsinghua's multimodal model with a CogViT vision encoder, multimodal multi-token prediction and joint RL, strong on multimodal coding and GUI-agent tasks while keeping text skills. (not read: fetch limit)
- [Length Value Model: Scalable Value Pretraining for Token-Level Length Modeling](https://arxiv.org/abs/2604.27039) — Frames output length as a token-level value-estimation problem (discounted return over remaining steps), enabling length-constraint matching and horizon prediction without annotations. (not read: fetch limit)
- [Synthetic Computers at Scale for Long-Horizon Productivity Simulation](https://arxiv.org/abs/2604.28181) — Microsoft generates realistic per-user computer environments with directory trees and documents, then runs long productivity simulations whose signals improve agents in and out of domain. (not read: fetch limit)
- [CO-DIRECTOR: Agentic Generative Video Storytelling](https://arxiv.org/abs/2604.24842) — Google's hierarchical multi-agent video pipeline treats storytelling as global optimisation, mixing multi-armed bandit exploration with local multimodal self-refinement to avoid semantic drift. (not read: fetch limit)
- [Recursive Multi-Agent Systems](https://arxiv.org/abs/2604.25917) — RecursiveMAS casts a multi-agent system as one recursive latent-space computation joined by a RecursiveLink module, trained with an inner-outer loop; it reports better accuracy, speed and fewer tokens than text-based collaboration. (not read: fetch limit)

### AI Tech Releases

- [Nemotron 3 Nano Omni (NVIDIA)](https://blogs.nvidia.com/blog/nemotron-3-nano-omni-multimodal-ai-agents/) — Small multimodal, long-context model tuned for agentic tasks. (not read: fetch limit)
- [Claude Security](https://claude.com/product/claude-security) — Beta add-on to Anthropic's enterprise offering that scans code for security vulnerabilities. (not read: fetch limit)
- [Claude for Creative Work](https://www.anthropic.com/news/claude-for-creative-work) — Tools and connectors that bring Claude into creative and design platforms. (not read: fetch limit)

### AI news

- [Anthropic's potential $900B+ valuation round could happen within two weeks (TechCrunch)](https://techcrunch.com/2026/04/30/anthropic-potential-900b-valuation-round-could-happen-within-two-weeks/) — Investors asked to submit allocations within 48 hours for a roughly $50B round, likely the last private raise before an IPO. (not read: fetch limit)
- [Legora extends Series D with an additional $50 million](https://legora.com/newsroom/legora-extends-series-d-with-additional-50-million-welcomes-atlassian-and-nventures-as-investors) — Atlassian and NVentures join; total round $600M at $5.6B post-money after passing $100M ARR. (not read: fetch limit)
- [Startup bringing brains to AI aims for $2.5B valuation (Bloomberg)](https://www.bloomberg.com/news/articles/2026-04-30/startup-bringing-brains-to-ai-aims-for-2-5-billion-valuation) — Thomas Reardon, who led Meta's Neural Band work, is raising for energy-efficient AI startup Flourish. (not read: paywall)
- [Parallel Web Systems Series B](https://parallel.ai/blog/series-b) — Parag Agrawal's web-search and research API for agents raised $100M led by Sequoia at $2B, five months after its Series A. (not read: fetch limit)
- [David Silver's Ineffable Intelligence (WIRED)](https://www.wired.com/story/david-silver-ai-ineffable-intelligence-reinforcement-learning/) — The AlphaGo researcher's London lab raised a $1.1B seed at $5.1B to build a "superlearner" that learns from experience rather than human data. (not read: fetch limit)
- [China blocks foreign acquisition of AI startup Manus (Reuters)](https://www.reuters.com/world/asia-pacific/china-blocks-foreign-acquisition-ai-startup-manus-2026-04-27/) — China's NDRC ordered Meta and Manus to unwind their roughly $2B deal. (not read: failed)
- [OpenAI models on Amazon Bedrock (About Amazon)](https://www.aboutamazon.com/news/aws/bedrock-openai-models) — Bedrock now hosts OpenAI's latest models and Codex, plus Bedrock Managed Agents built on OpenAI reasoning models. (not read: fetch limit)

## Packages and tools

- [Nemotron 3 Nano Omni](https://blogs.nvidia.com/blog/nemotron-3-nano-omni-multimodal-ai-agents/) — NVIDIA's small multimodal long-context model for agents. · area: ai-llm
- [Claude Security](https://claude.com/product/claude-security) — Anthropic's vulnerability-scanning product (beta). · area: security
- [Parallel](https://parallel.ai/) — Web search and research API built for AI agents. · area: ai-llm
- [Amazon Bedrock](https://aws.amazon.com/bedrock/) — AWS managed model service, now including OpenAI models and Bedrock Managed Agents. · area: ai-llm

## Worth learning next

- Bedrock Managed Agents versus building your own agent loop on Node.js: cost, control and lock-in for AWS-based backends.
- Multi-agent communication patterns (text messages vs shared state vs latent links) and their latency and token costs.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-853-last-week
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ded4e5d2260d7c)
