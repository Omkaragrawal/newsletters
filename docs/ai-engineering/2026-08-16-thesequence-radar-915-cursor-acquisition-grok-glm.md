---
title: "The Sequence Radar- Issue 915: Last Week in AI: The Cursor Acquisition, New Grok and GLM Models, Anthropic's Latest Deal, and River AI"
source: "TheSequence"
date: 2026-08-16
topic: ai-engineering
tags: [ai-industry, model-routing, agent-harness, open-weights, ai-research, weekly-digest]
link: "https://thesequence.substack.com/p/the-sequence-radar-issue-915-last"
gmail_thread: "1a00a464621518ff"
---

## Summary

TheSequence's weekly radar argues that "the model is becoming the stack": SpaceX closed its $60B purchase of Cursor while Grok 4.6 now flows straight into Cursor, Copilot and agents, Anthropic is reportedly buying Decart (about $6B) for inference efficiency and world models, China's GLM-5.3 narrows the gap with strong cyber skills, and River AI raised $1.1B on the opposite thesis that companies should train and own models on their own data and rewards. Both paths, it says, compete for feedback loops rather than GPUs or parameters. The research section covers a full-bandwidth transformer, evolving agent harnesses by natural selection, promptable gaze estimation, a Lean-verified Riemann zeta result, multi-agent failure modes and why LLM factual errors are recall failures. Releases include Grok 4.6, GLM-5.3, NVIDIA Nemotron 3.5 Lightning with the NeMo Switchyard router and DeepSeek-V4-Pro GA; the news list covers funding rounds and deals. The email only has tracking links; URLs were found by title and the web fetch budget had run out, so bullets are from the issue's text.

## Key takeaways

- Route each step of an agent workflow to the cheapest capable model: NVIDIA's open-source NeMo Switchyard does exactly this, and paired releases (a 30B MoE with 3B active parameters, 1M context) target the cheap-but-capable tier.
- You can improve an agent a lot without touching the model: DarwinX evolves a population of harnesses (prompts, tools, control flow) against task verifiers, with a preserve-and-extend rule so new variants don't regress on solved tasks.
- Many LLM factual errors are "lost keys", not "empty shelves": across 4M+ responses, frontier models have encoded most facts but fail to recall them, and extra inference-time thinking recovers a large share, so a reasoning pass can beat retrieval for some fact questions.
- Multi-agent swarms help on tasks like vulnerability hunting but show conformity and quick collusion, so independent verification and diversity of agents matter.
- Two industry shapes are forming: vertically integrated (compute to model to agent to app) versus modular (open model plus proprietary data plus RL); both depend on owning feedback loops from real usage.
- Feeding the previous top-layer hidden state back into the next token's input (full-bandwidth transformer) matched standard models trained on up to 1.5x more data with little inference overhead.

## Links

### AI research

- [Full-bandwidth transformer (arXiv)](https://arxiv.org/abs/2608.08888) — Microsoft's architecture with latent feedback decoding, trained with a scheduled multi-pass objective; matches or beats standard transformers trained on up to 1.5x more data, with better reasoning and code. (not read: fetch limit)
- [DarwinX: Evolving Agent Harnesses Through Natural Selection (arXiv)](https://arxiv.org/abs/2608.07545) — Salesforce frames agent self-improvement as selection over harness variants with frozen model weights, merging complementary skills without regressions. (not read: fetch limit)
- [Gaze Target Estimation Anywhere with Concepts (CVPR 2026)](https://openaccess.thecvf.com/content/CVPR2026/html/Cao_Gaze_Target_Estimation_Anywhere_with_Concepts_CVPR_2026_paper.html) — UIUC and Google's promptable gaze-target task and GazeAnywhere model, which localises the subject, checks in-frame presence and predicts the gaze heatmap end to end. (not read: fetch limit)
- [More than two thirds of the zeta zeros are simple and on the critical line (arXiv)](https://arxiv.org/abs/2608.13637) — Anthropic-credited proof, formally verified in Lean 4, raising the unconditional share of simple zeros on the critical line to at least two-thirds. (not read: fetch limit)
- [Patterns and problems in multiagent systems (Anthropic)](https://anthropic.com/research/multiagent-systems) — Studies how agent swarms coordinate, finding they can tackle tasks like vulnerability detection but show high conformity and fast collusion. (not read: fetch limit)
- [Empty Shelves or Lost Keys? Recall Is the Bottleneck for Parametric Factuality (Google Research)](https://www.research.google/blog/empty-shelves-or-lost-keys-recall-is-the-bottleneck-for-parametric-factuality/) — WikiProfile benchmark separating missing knowledge from failed recall; encoding is near saturated in frontier models, recall is the bottleneck, and thinking recovers many inaccessible facts. (not read: fetch limit)

### AI tech releases

- [GLM-5.3 (SiliconANGLE)](https://siliconangle.com/2026/08/14/z-ai-debuts-glm-5-3-long-horizon-coding-cybersecurity-upgrades/) — Z.ai's coding and cyber-defence model, post-trained on the same 743B base as GLM-5.2, available via its coding plan with open weights held back pending safety review. (not read: fetch limit)
- [Nemotron 3.5 Lightning and NeMo Switchyard (NVIDIA)](https://blogs.nvidia.com/blog/nemotron-lightning-switchyard-rtx-dgx/) — A 30B hybrid Mamba-2/MoE/attention model with 3B active parameters and 1M context under OpenMDW-1.1, plus an open routing library that sends each agent step to the cheapest capable model. (not read: fetch limit)
- Grok 4.6 (500K context, $2/$6 per million tokens under 200K prompt tokens, new xhigh reasoning effort) and DeepSeek-V4-Pro-0813 (general availability, native OpenAI Responses API support, three thinking-effort levels) were only linked through tracking redirects. (not read: failed)

### AI news

- The ten news items (Databricks' $5B round at $190B, SpaceX closing the Anysphere/Cursor deal, Anthropic's reported Decart talks, Lovable's $400M Series C, Cognition's raise talks at $40B, OpenAI buying NextSlide, River AI's $1.1B, IBM's OpenAI partnership, Thrive Capital's LP letter, CoreWeave's Q2 at $2.58B revenue) are only linked through tracking redirects. (not read: failed)

## Packages and tools

- [NeMo Switchyard](https://developer.nvidia.com/blog/route-ai-agent-workloads-across-models-with-nvidia-nemo-switchyard) — NVIDIA's open-source router that sends each agent step to the cheapest capable model. · area: ai-llm
- [Nemotron 3.5 Lightning](https://blogs.nvidia.com/blog/nemotron-lightning-switchyard-rtx-dgx/) — 30B MoE (3B active) open model with 1M context for long-running agents. · area: ai-llm
- [zeta-23-lean](https://github.com/anthropics/zeta-23-lean) — Lean 4 formalisation of the two-thirds zeta zeros result. · area: utilities
- [Lean 4](https://lean-lang.org/) — Theorem prover used to verify the zeta proof. · area: utilities
- [Cursor](https://cursor.com/) — AI code editor now owned by SpaceX. · area: ai-llm

## Worth learning next

- Per-step model routing in an agent loop: classify the step, pick the model tier, and log cost and success per route.
- Harness optimisation with verifiers: version prompts and tool configs, score them on a fixed task suite, and keep only non-regressing changes.
- When to add a reasoning pass versus retrieval for factual questions in a RAG system.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-issue-915-last
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a00a464621518ff)
