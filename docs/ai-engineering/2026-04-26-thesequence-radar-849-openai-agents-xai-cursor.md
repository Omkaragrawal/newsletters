---
title: "The Sequence Radar #849: Last Week in AI: OpenAI Ships Agents, xAI Eyes Cursor, DeepSeek and Kimi Advance"
source: "TheSequence"
date: 2026-04-26
topic: ai-engineering
tags: [ai-news, coding-agents, distributed-training, ai-research, ai-industry]
link: "https://thesequence.substack.com/p/the-sequence-radar-849-last-week"
gmail_thread: "19dc97d970087def"
---

## Summary

TheSequence's weekly radar. The editorial argues the week's real story is AI becoming operational: GPT-5.5, ChatGPT workspace agents and Images 2.0 turn ChatGPT into a multimodal work environment, the xAI/SpaceX option on Cursor targets the coding loop where agent progress is measurable, and DeepSeek V4 and Kimi K2.6 compress the frontier from the open side on long context, coding and cost. The research section covers resilient distributed pre-training (Decoupled DiLoCo), a diffusion LLM for unified multimodal work, continual skill learning for agents, test-time scaling for coding agents, a real-world coding-agent dataset and automated domain adaptation. Ten funding and compute deals close the issue.

## Key takeaways

- The product is now model plus harness: tools, memory, permissions, environment and feedback loop; code is the ideal agent domain because progress is explicit and testable.
- Decoupled DiLoCo splits training into asynchronously synced learner units so one failure doesn't stall the run: 88% goodput under heavy failures vs 27% for data-parallel, about the same benchmark quality, and a fraction of the cross-datacenter bandwidth.
- For long-horizon coding agents, compressing noisy rollouts into structured summaries enables test-time scaling: Recursive Tournament Voting in parallel and Parallel-Distill-Refine sequentially.
- SWE-chat (6,000+ real sessions, 355,000 tool calls) finds vibe coding costly and more vulnerability-prone, with users often interrupting the agent.
- Compute deals dominate: Anthropic's $100B+ ten-year AWS commitment (up to 5GW of Trainium) and Google's up-to-$40B investment with 5GW of TPUs; Meta buying tens of millions of Graviton5 cores signals agentic inference pulling demand back toward CPUs.

## Links

### AI research

- [Decoupled DiLoCo for resilient distributed pre-training](https://deepmind.google/blog/decoupled-diloco/) — DeepMind's Pathways-based design that runs separate learner units exchanging updates asynchronously; it kept 88% goodput under high failure rates (27% for data-parallel), matched conventional Gemma 4 training on benchmarks, and trained a 12B model across four US regions over 2-5 Gbps links far faster than synchronous training.
- [LLaDA2.0-Uni](https://arxiv.org/abs/2604.20796) — Ant Group's discrete diffusion LLM that tokenizes images semantically and uses block-level masked diffusion to both understand and generate multimodal content. (not read: fetch limit)
- [SkillLearnBench](https://arxiv.org/html/2604.20087v1) — CMU and Amazon benchmark of continual learning for agent skill generation over 20 real tasks; methods beat no-skill baselines but trail human-written skills. (not read: fetch limit)
- [Scaling test-time compute for agentic coding](https://arxiv.org/abs/2604.16529) — Converts rollout trajectories into compact summaries, then scales with Recursive Tournament Voting and Parallel-Distill-Refine to lift frontier models on agentic benchmarks. (not read: fetch limit)
- SWE-chat: coding agent interactions from real users — Stanford dataset of real coding-agent sessions showing cost, security and interruption patterns. (not read: link not resolved)
- [AutoAdapt](https://www.microsoft.com/en-us/research/blog/autoadapt-automated-domain-adaptation-for-large-language-models/) — Microsoft framework using debating agents and an LLM surrogate for hyperparameter search to automate domain adaptation, reporting 25% relative accuracy gains. (not read: fetch limit)

### AI tech releases

- [DeepSeek V4 announcement](https://x.com/deepseek_ai/status/2047516922263285776) — New DeepSeek release with 1M context and strong agentic ability. (not read: failed)
- [Kimi K2.6](https://www.kimi.com/blog/kimi-k2-6) — Moonshot's release focused on agentic coding. (not read: fetch limit)
- [Introducing ChatGPT Images 2.0](https://openai.com/index/introducing-chatgpt-images-2-0/) — Better text rendering, multilingual support and "images with thinking". (not read: fetch limit)
- [Introducing workspace agents in ChatGPT](https://openai.com/index/introducing-workspace-agents-in-chatgpt/) — Shared agents that run long workflows inside ChatGPT and tools like Slack. (not read: fetch limit)
- [huggingface/ml-intern](https://github.com/huggingface/ml-intern) — Hugging Face's ML research and coding agent; the repo is now archived and the agent lives on inside HuggingChat's chat-ui as an "ml-intern" mode.

### AI news

- [Musk's $60B gamble on Cursor](https://www.bloomberg.com/news/articles/2026-04-22/musk-makes-60-billion-gamble-after-xai-slips-behind-in-coding) — SpaceX pre-empted Cursor's funding round with an acquisition option and a $10B collaboration fee. (not read: paywall)
- [Infosys and OpenAI collaboration](https://www.infosys.com/newsroom/press-releases/2026/collaboration-accelerate-enterprise-ai-transformation.html) — Topaz Fabric combined with Codex for enterprise engineering and legacy modernization. (not read: fetch limit)
- [NeoCognition emerges with $40M seed](https://www.prnewswire.com/news-releases/neocognition-emerges-from-stealth-with-40-million-seed-round-to-advance-specialized-intelligence-and-expert-agents-302749108.html) — Agent lab building self-learning agents that model specific work environments. (not read: fetch limit)
- [Anthropic and Amazon compute](https://www.anthropic.com/news/anthropic-amazon-compute) — $5B more from Amazon and a $100B+ ten-year AWS commitment for up to 5GW of Trainium capacity. (not read: fetch limit)
- [Investing in Australia's AI future](https://news.microsoft.com/source/asia/features/investing-in-australias-ai-future/) — Microsoft's A$25B plan for Azure AI capacity, cyber defence and skills. (not read: fetch limit)
- [Bezos's physical-AI lab closes round at $38B](https://www.bloomberg.com/news/articles/2026-04-23/bezos-s-physical-ai-lab-has-closed-round-at-38-billion-value) — Project Prometheus raised $10B. (not read: paywall)
- [Sierra acquires Fragment](https://sierra.ai/blog/sierra-acquires-fragment-in-france) — Sierra's third 2026 acquisition, anchoring agent work in France. (not read: fetch limit)
- [ComfyUI raises $30M](https://blog.comfy.org/p/comfyui-raises-30m-to-scale-open) — Funding at a $500M valuation for the node-based generative media tool. (not read: fetch limit)
- [Google plans to invest up to $40B in Anthropic](https://www.bloomberg.com/news/articles/2026-04-24/google-plans-to-invest-up-to-40-billion-in-anthropic) — $10B now at a $350B valuation plus milestone-based tranches and 5GW of TPU compute. (not read: paywall)
- [Meta partners with AWS on Graviton chips](https://about.fb.com/news/2026/04/meta-partners-with-aws-on-graviton-chips-to-power-agentic-ai/) — Multi-year deal for tens of millions of Graviton5 cores for agentic inference. (not read: fetch limit)

## Packages and tools

- [ml-intern](https://github.com/huggingface/ml-intern) — Hugging Face agent that researches and writes ML code (archived; now in HuggingChat). · area: ai-llm
- [ComfyUI](https://github.com/comfyanonymous/ComfyUI) — Node-based workflow tool for generative media. · area: ai-llm
- [Kimi K2.6](https://www.kimi.com/blog/kimi-k2-6) — Moonshot model for agentic coding. · area: ai-llm

## Worth learning next

- Read the test-time scaling paper for ideas on running several coding-agent attempts and picking the best via summaries.
- Learn how asynchronous, fault-tolerant training (DiLoCo family) differs from synchronous data parallelism.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-849-last-week
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dc97d970087def)
